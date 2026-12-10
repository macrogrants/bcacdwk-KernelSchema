# 按操作选择 CCCL 的 PTX wrapper


<a id="barrier-cluster"></a>

## barrier_cluster

cluster barrier 将到达与等待拆开；带 relaxed、release 或 acquire 形式按具体签名核存储顺序。 固定 CCCL 87686768 有 5 个重载，5 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/barrier_cluster.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/barrier_cluster.h 的具体定义共同选签名。

<a id="w-354e0904126af2fd"></a> **`barrier_cluster_arrive`** 选择 `barrier.cluster.arrive`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/barrier_cluster.rst#L11)

<a id="w-d63d1b4e335c384b"></a> **`barrier_cluster_wait`** 选择 `barrier.cluster.wait`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/barrier_cluster.rst#L20)

<a id="w-d0d6af7a5e357c65"></a> **`barrier_cluster_arrive`** 选择 `barrier.cluster.arrive.release`。 编译期标签 `sem_release`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/barrier_cluster.rst#L30)

<a id="w-7fe1c94725bbbfe1"></a> **`barrier_cluster_arrive`** 选择 `barrier.cluster.arrive.relaxed`。 编译期标签 `sem_relaxed`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/barrier_cluster.rst#L41)

<a id="w-07443a97124d04ab"></a> **`barrier_cluster_wait`** 选择 `barrier.cluster.wait.acquire`。 编译期标签 `sem_acquire`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/barrier_cluster.rst#L52)

<a id="bfind"></a>

## bfind

为整数输入查找最高有效的非符号位；shiftamt 选项改变输出所表达的位置。 固定 CCCL 87686768 有 8 个重载，8 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/bfind.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h 的具体定义共同选签名。

<a id="w-85d6ce15ffbe30f6"></a> **`bfind`** 选择 `bfind.u32`。 数据或立即数 `uint32_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L10)

<a id="w-2494c1fbbeb3e974"></a> **`bfind_shiftamt`** 选择 `bfind.shiftamt.u32`。 数据或立即数 `uint32_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L19)

<a id="w-0375b9353eff845c"></a> **`bfind`** 选择 `bfind.u64`。 数据或立即数 `uint64_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L28)

<a id="w-0a9e8d94f7ec7b2e"></a> **`bfind_shiftamt`** 选择 `bfind.shiftamt.u64`。 数据或立即数 `uint64_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L37)

<a id="w-cecf8dc1de0fe54c"></a> **`bfind`** 选择 `bfind.s32`。 数据或立即数 `int32_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L46)

<a id="w-6db1100c0c868caf"></a> **`bfind_shiftamt`** 选择 `bfind.shiftamt.s32`。 数据或立即数 `int32_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L55)

<a id="w-f11c264e1f7f4d3b"></a> **`bfind`** 选择 `bfind.s64`。 数据或立即数 `int64_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L64)

<a id="w-fa3f6727c003f704"></a> **`bfind_shiftamt`** 选择 `bfind.shiftamt.s64`。 数据或立即数 `int64_t a_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bfind.rst#L73)

<a id="bmsk"></a>

## bmsk

由起始位与宽度构造位掩码；wrap/clamp 边界按 PTX 变体。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/bmsk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/bmsk.h 的具体定义共同选签名。

<a id="w-4d826b8dabb54831"></a> **`bmsk_clamp`** 选择 `bmsk.clamp.b32`。 数据或立即数 `uint32_t a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 7.6，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bmsk.rst#L10)

<a id="w-b2a3e0a7599db03f"></a> **`bmsk_wrap`** 选择 `bmsk.wrap.b32`。 数据或立即数 `uint32_t a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 7.6，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/bmsk.rst#L20)

<a id="clusterlaunchcontrol"></a>

## clusterlaunchcontrol

try_cancel 请求取消未发起的 cluster，并用 mbarrier 跟踪完成；取得返回记录后 query 成功状态与三维 CTA id。 固定 CCCL 87686768 有 7 个重载，8 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h 的具体定义共同选签名。

<a id="w-b685783105b2da61"></a> **`clusterlaunchcontrol_try_cancel`** 选择 `clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.b128`。 数据或立即数 `void* addr`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst#L10)

<a id="w-fbb39426c79e83d9"></a> **`clusterlaunchcontrol_try_cancel_multicast`** 选择 `clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128`。 数据或立即数 `void* addr`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_110a`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst#L20)

<a id="w-27f2261e7f760867"></a> **`clusterlaunchcontrol_query_cancel_is_canceled`** 选择 `clusterlaunchcontrol.query_cancel.is_canceled.pred.b128`。 数据或立即数 `B128 try_cancel_response`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst#L30)

<a id="w-4775f4e51d144012"></a> **`clusterlaunchcontrol_query_cancel_get_first_ctaid_x`** 选择 `clusterlaunchcontrol.query_cancel.get_first_ctaid::x.b32.b128`。 数据或立即数 `B128 try_cancel_response`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst#L39)

<a id="w-8fa36e3c99e5a4e1"></a> **`clusterlaunchcontrol_query_cancel_get_first_ctaid_y`** 选择 `clusterlaunchcontrol.query_cancel.get_first_ctaid::y.b32.b128`。 数据或立即数 `B128 try_cancel_response`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst#L48)

<a id="w-ea4a3af2f8956537"></a> **`clusterlaunchcontrol_query_cancel_get_first_ctaid_z`** 选择 `clusterlaunchcontrol.query_cancel.get_first_ctaid::z.b32.b128`。 数据或立即数 `B128 try_cancel_response`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst#L57)

<a id="w-fbecd4938a3eae9e"></a> **`clusterlaunchcontrol_query_cancel_get_first_ctaid`** 选择 `clusterlaunchcontrol.query_cancel.get_first_ctaid.v4.b32.b128`。 数据或立即数 `B32 (&block_dim)[4]`, `B128 try_cancel_response`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst#L66)

<a id="cp-async-bulk"></a>

## cp_async_bulk

bulk 异步复制由源/目空间决定 completion 机制；global 入 shared 指定 shared barrier，反向按 bulk group 追踪。 固定 CCCL 87686768 有 6 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk.h 的具体定义共同选签名。

<a id="w-115649063084b7a9"></a> **`cp_async_bulk`** 选择 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* srcMem`, `const uint32_t& size`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst#L12)

<a id="w-307b0ad645f845c3"></a> **`cp_async_bulk`** 选择 `cp.async.bulk.shared::cta.global.mbarrier::complete_tx::bytes`。 编译期标签 `space_shared`, `space_global`。 数据或立即数 `void* dstMem`, `const void* srcMem`, `const uint32_t& size`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst#L28)

<a id="w-94958c13f8b44f61"></a> **`cp_async_bulk_ignore_oob`** 选择 `cp.async.bulk.shared::cta.global.mbarrier::complete_tx::bytes.ignore_oob`。 编译期标签 `space_shared`, `space_global`。 数据或立即数 `void* dstMem`, `const void* srcMem`, `const uint32_t& size`, `const uint32_t& ignoreBytesLeft`, `const uint32_t& ignoreBytesRight`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 9.2，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst#L44)

<a id="w-2702384043f5f659"></a> **`cp_async_bulk`** 选择 `cp.async.bulk.shared::cluster.shared::cta.mbarrier::complete_tx::bytes`。 编译期标签 `space_cluster`, `space_shared`。 数据或立即数 `void* dstMem`, `const void* srcMem`, `const uint32_t& size`, `uint64_t* rdsmem_bar`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst#L62)

<a id="w-68f4a8ab8ac78f9a"></a> **`cp_async_bulk`** 选择 `cp.async.bulk.global.shared::cta.bulk_group`。 编译期标签 `space_global`, `space_shared`。 数据或立即数 `void* dstMem`, `const void* srcMem`, `const uint32_t& size`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst#L78)

<a id="w-e344861a63b9b429"></a> **`cp_async_bulk_cp_mask`** 选择 `cp.async.bulk.global.shared::cta.bulk_group.cp_mask`。 编译期标签 `space_global`, `space_shared`。 数据或立即数 `void* dstMem`, `const void* srcMem`, `const uint32_t& size`, `const uint16_t& byteMask`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst#L93)

<a id="cp-async-bulk-commit-group"></a>

## cp_async_bulk_commit_group

提交当前线程此前未提交的 bulk-group 操作。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_commit_group.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_commit_group.h 的具体定义共同选签名。

<a id="w-c15e25864ddb84aa"></a> **`cp_async_bulk_commit_group`** 选择 `cp.async.bulk.commit_group`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_commit_group.rst#L10)

<a id="cp-async-bulk-multicast"></a>

## cp_async_bulk_multicast

按 cluster CTA mask 复制至各目标 CTA 同一 shared 偏移。 固定 CCCL 87686768 有 1 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_multicast.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_multicast.h 的具体定义共同选签名。

<a id="w-ca655bf039519660"></a> **`cp_async_bulk`** 选择 `cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* srcMem`, `const uint32_t& size`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_110a`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_multicast.rst#L12)

<a id="cp-async-bulk-tensor"></a>

## cp_async_bulk_tensor

用 tensor map 与具名维数的坐标访问 tensor tile；方向决定 mbarrier/组完成。 固定 CCCL 87686768 有 25 个重载，75 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h 的具体定义共同选签名。

[按签名选择 cp_async_bulk_tensor 的精确变体](cp-async-bulk-tensor-typed-operands.md)。

<a id="cp-async-bulk-tensor-gather-scatter"></a>

## cp_async_bulk_tensor_gather_scatter

gather4/scatter4 以特定模式的坐标向量和 2D tensor map 取/写多个条带，按方向和目标选择包装。 固定 CCCL 87686768 有 7 个重载，37 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.h 的具体定义共同选签名。

<a id="w-f8ea3301d31f0d69"></a> **`cp_async_bulk_tensor_tile_gather4`** 选择 `cp.async.bulk.tensor.2d.shared::cta.global.tile::gather4.mbarrier::complete_tx::bytes`。 编译期标签 `space_shared`, `space_global`。 数据或立即数 `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst#L12)

<a id="w-ff6c58d5cb0fb65c"></a> **`cp_async_bulk_tensor_tile_gather4`** 选择 `cp.async.bulk.tensor.2d.shared::cta.global.tile::gather4.mbarrier::complete_tx::bytes.cta_group::1`。 编译期标签 `space_shared`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst#L29)

<a id="w-0a57361a099d30ed"></a> **`cp_async_bulk_tensor_tile_gather4`** 选择 `cp.async.bulk.tensor.2d.shared::cta.global.tile::gather4.mbarrier::complete_tx::bytes.cta_group::2`。 编译期标签 `space_shared`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst#L47)

<a id="w-f9c3f0e7429a2c75"></a> **`cp_async_bulk_tensor_tile_gather4`** 选择 `cp.async.bulk.tensor.2d.shared::cluster.global.tile::gather4.mbarrier::complete_tx::bytes.multicast::cluster`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst#L64)

<a id="w-b9dea9cdee72a8ae"></a> **`cp_async_bulk_tensor_tile_gather4`** 选择 `cp.async.bulk.tensor.2d.shared::cluster.global.tile::gather4.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::1`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst#L82)

<a id="w-44bddf9adf5e0c20"></a> **`cp_async_bulk_tensor_tile_gather4`** 选择 `cp.async.bulk.tensor.2d.shared::cluster.global.tile::gather4.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::2`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst#L101)

<a id="w-fb2881467f3c683d"></a> **`cp_async_bulk_tensor_tile_scatter4`** 选择 `cp.async.bulk.tensor.2d.global.shared::cta.tile::scatter4.bulk_group`。 编译期标签 `space_global`, `space_shared`。 数据或立即数 `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `const void* srcMem`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst#L119)

<a id="cp-async-bulk-tensor-multicast"></a>

## cp_async_bulk_tensor_multicast

TMA tensor multicast 同时需要 descriptor、逻辑坐标和目的 CTA 掩码。 固定 CCCL 87686768 有 15 个重载，95 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h 的具体定义共同选签名。

<a id="w-fddb72384e54ae26"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.1d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[1]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L12)

<a id="w-1960a7b5ba52dafa"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.1d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::1`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[1]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L30)

<a id="w-81e6836dda31db63"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.1d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::2`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[1]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L49)

<a id="w-63768d427086a2ea"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[2]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L67)

<a id="w-4e5fa476fc7bb645"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::1`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[2]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L85)

<a id="w-5e74e77c8a64e274"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::2`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[2]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L104)

<a id="w-1588ba7acb21f4a3"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.3d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[3]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L122)

<a id="w-a606a0b502e91621"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.3d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::1`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[3]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L140)

<a id="w-cfa729b875af276e"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.3d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::2`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[3]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L159)

<a id="w-6b3f5c301840a8b5"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.4d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[4]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L177)

<a id="w-9b04825811442857"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.4d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::1`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[4]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L195)

<a id="w-2f0bc2a8c71c1f50"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.4d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::2`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[4]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L214)

<a id="w-7d5bab5e409eec76"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.5d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L232)

<a id="w-ef2ef0a3c602f248"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.5d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::1`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L250)

<a id="w-2eb3632b979edaa1"></a> **`cp_async_bulk_tensor`** 选择 `cp.async.bulk.tensor.5d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster.cta_group::2`。 编译期标签 `space_cluster`, `space_global`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `void* dstMem`, `const void* tensorMap`, `const int32_t (&tensorCoords)[5]`, `uint64_t* smem_bar`, `const uint16_t& ctaMask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst#L269)

<a id="cp-async-bulk-wait-group"></a>

## cp_async_bulk_wait_group

等待在飞 bulk-group 数降至立即数上限，read 版只要求相应读取完成。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_wait_group.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_wait_group.h 的具体定义共同选签名。

<a id="w-39dd9ebb1c7cef9c"></a> **`cp_async_bulk_wait_group`** 选择 `cp.async.bulk.wait_group`。 数据或立即数 `n32_t<N32> N`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_wait_group.rst#L10)

<a id="w-ee3554a9b538c9d6"></a> **`cp_async_bulk_wait_group_read`** 选择 `cp.async.bulk.wait_group.read`。 数据或立即数 `n32_t<N32> N`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_wait_group.rst#L19)

<a id="cp-async-mbarrier-arrive"></a>

## cp_async_mbarrier_arrive

把此前 cp.async 的完成与 barrier 到达关联；noinc 形式预设到达记账。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_mbarrier_arrive.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_mbarrier_arrive.h 的具体定义共同选签名。

<a id="w-d5eb770c2843d0d2"></a> **`cp_async_mbarrier_arrive`** 选择 `cp.async.mbarrier.arrive.b64`。 数据或立即数 `uint64_t* addr`。 该版生成文档给出 PTX ISA 7.0，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_mbarrier_arrive.rst#L10)

<a id="cp-async-mbarrier-arrive-noinc"></a>

## cp_async_mbarrier_arrive_noinc

noinc 关联此前 cp.async 与已预留的 barrier arrival；初始化计数须匹配。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_mbarrier_arrive_noinc.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_mbarrier_arrive_noinc.h 的具体定义共同选签名。

<a id="w-4415a80a6b97d8e8"></a> **`cp_async_mbarrier_arrive_noinc`** 选择 `cp.async.mbarrier.arrive.noinc.b64`。 数据或立即数 `uint64_t* addr`。 该版生成文档给出 PTX ISA 7.0，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_async_mbarrier_arrive_noinc.rst#L10)

<a id="cp-reduce-async-bulk"></a>

## cp_reduce_async_bulk

对异步 bulk 数据做指定归约；类型与操作以及完成机制由 overload 决定。 固定 CCCL 87686768 有 35 个重载，32 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h 的具体定义共同选签名。

[按签名选择 cp_reduce_async_bulk 的精确变体](cp-reduce-async-bulk-typed-operands.md)。

<a id="cp-reduce-async-bulk-bf16"></a>

## cp_reduce_async_bulk_bf16

BF16/bf16x2 bulk 归约必须按实际指令的归约运算与元素表示匹配。 固定 CCCL 87686768 有 3 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_bf16.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_bf16.h 的具体定义共同选签名。

<a id="w-3140c6efcc052962"></a> **`cp_reduce_async_bulk`** 选择 `cp.reduce.async.bulk.global.shared::cta.bulk_group.min.bf16`。 编译期标签 `space_global`, `space_shared`, `op_min`。 数据或立即数 `__nv_bfloat16* dstMem`, `const __nv_bfloat16* srcMem`, `uint32_t size`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_bf16.rst#L14)

<a id="w-ca06698d36e8e69e"></a> **`cp_reduce_async_bulk`** 选择 `cp.reduce.async.bulk.global.shared::cta.bulk_group.max.bf16`。 编译期标签 `space_global`, `space_shared`, `op_max`。 数据或立即数 `__nv_bfloat16* dstMem`, `const __nv_bfloat16* srcMem`, `uint32_t size`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_bf16.rst#L32)

<a id="w-a6a517311405b5b6"></a> **`cp_reduce_async_bulk`** 选择 `cp.reduce.async.bulk.global.shared::cta.bulk_group.add.noftz.bf16`。 编译期标签 `space_global`, `space_shared`, `op_add`。 数据或立即数 `__nv_bfloat16* dstMem`, `const __nv_bfloat16* srcMem`, `uint32_t size`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_bf16.rst#L50)

<a id="cp-reduce-async-bulk-f16"></a>

## cp_reduce_async_bulk_f16

F16/f16x2 bulk 归约须核 packed 布局、归约 op 与类型。 固定 CCCL 87686768 有 3 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_f16.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_f16.h 的具体定义共同选签名。

<a id="w-e51a9bcf7a42004b"></a> **`cp_reduce_async_bulk`** 选择 `cp.reduce.async.bulk.global.shared::cta.bulk_group.min.f16`。 编译期标签 `space_global`, `space_shared`, `op_min`。 数据或立即数 `__half* dstMem`, `const __half* srcMem`, `uint32_t size`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_f16.rst#L14)

<a id="w-da2c77b718feae1c"></a> **`cp_reduce_async_bulk`** 选择 `cp.reduce.async.bulk.global.shared::cta.bulk_group.max.f16`。 编译期标签 `space_global`, `space_shared`, `op_max`。 数据或立即数 `__half* dstMem`, `const __half* srcMem`, `uint32_t size`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_f16.rst#L32)

<a id="w-c499653d334d471f"></a> **`cp_reduce_async_bulk`** 选择 `cp.reduce.async.bulk.global.shared::cta.bulk_group.add.noftz.f16`。 编译期标签 `space_global`, `space_shared`, `op_add`。 数据或立即数 `__half* dstMem`, `const __half* srcMem`, `uint32_t size`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_f16.rst#L50)

<a id="cp-reduce-async-bulk-tensor"></a>

## cp_reduce_async_bulk_tensor

按 tensor map 指定的 tile 做异步 reduction store，类型、归约 op 与 completion 各有变体。 固定 CCCL 87686768 有 40 个重载，5 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_tensor.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h 的具体定义共同选签名。

[按签名选择 cp_reduce_async_bulk_tensor 的精确变体](cp-reduce-async-bulk-tensor-typed-operands.md)。

<a id="elect-sync"></a>

## elect_sync

参与的 active warp lanes 选出一名 leader；参与 mask 与 predicate 决定哪一 lane 发单线程指令。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/elect_sync.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/elect_sync.h 的具体定义共同选签名。

<a id="w-883f45d6a57986e2"></a> **`elect_sync`** 选择 `elect.sync`。 数据或立即数 `const uint32_t& membermask`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/elect_sync.rst#L10)

<a id="exit"></a>

## exit

终止调用线程；集体操作所需参与者应在退出前完成协议。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/exit.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/exit.h 的具体定义共同选签名。

<a id="w-f9771164cef42e72"></a> **`exit`** 选择 `exit`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/exit.rst#L10)

<a id="fence"></a>

## fence

按指定 memory ordering 与 scope 排序 memory operations。 固定 CCCL 87686768 有 16 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence.h 的具体定义共同选签名。

<a id="w-28314dd34587da66"></a> **`fence`** 选择 `fence.sc.cta`。 编译期标签 `sem_sc`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 6.0，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L12)

<a id="w-f18bc615f3137e7e"></a> **`fence`** 选择 `fence.sc.gpu`。 编译期标签 `sem_sc`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 6.0，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L24)

<a id="w-a292e4e2c6c6a5ae"></a> **`fence`** 选择 `fence.sc.sys`。 编译期标签 `sem_sc`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 6.0，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L36)

<a id="w-027fc983010aea8e"></a> **`fence`** 选择 `fence.sc.cluster`。 编译期标签 `sem_sc`, `scope_cluster`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L48)

<a id="w-4a8edf33be001c1d"></a> **`fence`** 选择 `fence.acq_rel.cta`。 编译期标签 `sem_acq_rel`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 6.0，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L60)

<a id="w-b2b2136f98d56a71"></a> **`fence`** 选择 `fence.acq_rel.gpu`。 编译期标签 `sem_acq_rel`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 6.0，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L72)

<a id="w-43afcc8962275838"></a> **`fence`** 选择 `fence.acq_rel.sys`。 编译期标签 `sem_acq_rel`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 6.0，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L84)

<a id="w-f52d6e192486befe"></a> **`fence`** 选择 `fence.acq_rel.cluster`。 编译期标签 `sem_acq_rel`, `scope_cluster`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L96)

<a id="w-c02e6cedb24dd031"></a> **`fence`** 选择 `fence.acquire.cta`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L108)

<a id="w-9c0eecdf1dbae384"></a> **`fence`** 选择 `fence.acquire.cluster`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L120)

<a id="w-a7128b452f374dd3"></a> **`fence`** 选择 `fence.acquire.gpu`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L132)

<a id="w-af7b55c94a8b9461"></a> **`fence`** 选择 `fence.acquire.sys`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L144)

<a id="w-feedad5765af79f2"></a> **`fence`** 选择 `fence.release.cta`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L156)

<a id="w-68e6703bf406f61b"></a> **`fence`** 选择 `fence.release.cluster`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L168)

<a id="w-9c29e9ef3a1dcc03"></a> **`fence`** 选择 `fence.release.gpu`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L180)

<a id="w-c3dfad3e37e8ca78"></a> **`fence`** 选择 `fence.release.sys`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence.rst#L192)

<a id="fence-mbarrier-init"></a>

## fence_mbarrier_init

使 cluster 范围的 mbarrier 初始化具备相应可见性，和 phase wait 分开。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_mbarrier_init.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_mbarrier_init.h 的具体定义共同选签名。

<a id="w-5ae98ae7b822a0f4"></a> **`fence_mbarrier_init`** 选择 `fence.mbarrier_init.release.cluster`。 编译期标签 `sem_release`, `scope_cluster`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_mbarrier_init.rst#L12)

<a id="fence-proxy-alias"></a>

## fence_proxy_alias

给 alias proxy 间访问建立顺序。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_alias.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_alias.h 的具体定义共同选签名。

<a id="w-2fc6f5a4e0b3592b"></a> **`fence_proxy_alias`** 选择 `fence.proxy.alias`。 该版生成文档给出 PTX ISA 7.5，目标 `SM_70`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_alias.rst#L10)

<a id="fence-proxy-async"></a>

## fence_proxy_async

给 generic 与 async proxy 的访问建立次序，按 state space 取变体。 固定 CCCL 87686768 有 4 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_async.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async.h 的具体定义共同选签名。

<a id="w-f01c763cbfce5710"></a> **`fence_proxy_async`** 选择 `fence.proxy.async`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_async.rst#L10)

<a id="w-83a12238a2b6bd97"></a> **`fence_proxy_async`** 选择 `fence.proxy.async.global`。 数据或立即数 `space_t<Space> space`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_async.rst#L19)

<a id="w-d794e01665409a29"></a> **`fence_proxy_async`** 选择 `fence.proxy.async.shared::cluster`。 数据或立即数 `space_t<Space> space`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_async.rst#L29)

<a id="w-abfc937082fb898c"></a> **`fence_proxy_async`** 选择 `fence.proxy.async.shared::cta`。 数据或立即数 `space_t<Space> space`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_async.rst#L39)

<a id="fence-proxy-async-generic-sync-restrict"></a>

## fence_proxy_async_generic_sync_restrict

限制到指定 shared 作用域与 generic/async 两代理方向。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.h 的具体定义共同选签名。

<a id="w-d0e6749c0bca6feb"></a> **`fence_proxy_async_generic_sync_restrict`** 选择 `fence.proxy.async::generic.acquire.sync_restrict::shared::cluster.cluster`。 编译期标签 `sem_acquire`, `space_cluster`, `scope_cluster`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.rst#L13)

<a id="w-c6f747a0bf42fab4"></a> **`fence_proxy_async_generic_sync_restrict`** 选择 `fence.proxy.async::generic.release.sync_restrict::shared::cta.cluster`。 编译期标签 `sem_release`, `space_shared`, `scope_cluster`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.rst#L27)

<a id="fence-proxy-tensormap-generic"></a>

## fence_proxy_tensormap_generic

在 tensormap 与 generic proxy 间建立较新 descriptor 的可见性，依 acquire/release 形式。 固定 CCCL 87686768 有 8 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h 的具体定义共同选签名。

<a id="w-769e0fffa20bca3e"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.release.cta`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L12)

<a id="w-151d96a43a724737"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.release.cluster`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L24)

<a id="w-b698d84aff2926c7"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.release.gpu`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L36)

<a id="w-9f07121182d94953"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.release.sys`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L48)

<a id="w-fc33557508e612dc"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.acquire.cta`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `const void* addr`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L60)

<a id="w-670d7f6f4238e8e0"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.acquire.cluster`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `const void* addr`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L74)

<a id="w-6546eac13a337a29"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.acquire.gpu`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `const void* addr`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L88)

<a id="w-83f0b83efcf443f9"></a> **`fence_proxy_tensormap_generic`** 选择 `fence.proxy.tensormap::generic.acquire.sys`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `const void* addr`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst#L102)

<a id="fence-sync-restrict"></a>

## fence_sync_restrict

将 fence 的同步作用限制到指定空间/作用域。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_sync_restrict.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_sync_restrict.h 的具体定义共同选签名。

<a id="w-4c1f07e1e55922ed"></a> **`fence_sync_restrict`** 选择 `fence.acquire.sync_restrict::shared::cluster.cluster`。 编译期标签 `sem_acquire`, `space_cluster`, `scope_cluster`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_sync_restrict.rst#L13)

<a id="w-b75fe1219308a4b3"></a> **`fence_sync_restrict`** 选择 `fence.release.sync_restrict::shared::cta.cluster`。 编译期标签 `sem_release`, `space_shared`, `scope_cluster`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/fence_sync_restrict.rst#L27)

<a id="get-sreg"></a>

## get_sreg

读取具名 PTX special register；返回类型和是否另有 target 声明依该 register 的 wrapper。 固定 CCCL 87686768 有 48 个重载，31 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/get_sreg.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h 的具体定义共同选签名。

[按签名选择 get_sreg 的精确变体](get-sreg-typed-operands.md)。

<a id="getctarank"></a>

## getctarank

从所属 cluster 的 shared 地址求对应 CTA rank。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/getctarank.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/getctarank.h 的具体定义共同选签名。

<a id="w-f5cbe31cade7d509"></a> **`getctarank`** 选择 `getctarank.shared::cluster.u32`。 编译期标签 `space_cluster`。 数据或立即数 `const void* addr`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/getctarank.rst#L11)

<a id="ld"></a>

## ld

显式 load 的地址空间、缓存与内存序选项随 overload；类型尺寸不同须取对应指针与返回值。 固定 CCCL 87686768 有 176 个重载，176 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/ld.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/ld.h 的具体定义共同选签名。

[按签名选择 ld 的精确变体](ld-typed-operands.md)。

<a id="mbarrier-arrive"></a>

## mbarrier_arrive

向当前 phase 到达，并依具体语法返回 state 或通知。 固定 CCCL 87686768 有 14 个重载，10 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h 的具体定义共同选签名。

<a id="w-f329a13de79f1e3e"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.shared.b64`。 数据或立即数 `uint64_t* addr`。 该版生成文档给出 PTX ISA 7.0，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L10)

<a id="w-33b8ffc5c949c413"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.shared::cta.b64`。 数据或立即数 `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L19)

<a id="w-31f30e42ea85ad33"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.release.cta.shared::cta.b64`。 编译期标签 `sem_release`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L32)

<a id="w-2c358160e68431c9"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.release.cluster.shared::cta.b64`。 编译期标签 `sem_release`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L47)

<a id="w-ba6060324297f9f9"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.release.cta.shared::cta.b64`。 编译期标签 `sem_release`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L62)

<a id="w-fab177582227dd7c"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.release.cluster.shared::cta.b64`。 编译期标签 `sem_release`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L78)

<a id="w-efb9d150cc60fc82"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.release.cluster.shared::cluster.b64`。 编译期标签 `sem_release`, `scope_cluster`, `space_cluster`。 数据或立即数 `uint64_t* addr`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L94)

<a id="w-055af6ad2b21232a"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.release.cluster.shared::cluster.b64`。 编译期标签 `sem_release`, `scope_cluster`, `space_cluster`。 数据或立即数 `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L109)

<a id="w-7714513ca6f8d313"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L125)

<a id="w-3bc3856016165e44"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L141)

<a id="w-79d36e70f8380e5c"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L157)

<a id="w-927bddcb79272957"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L172)

<a id="w-ebf87f6d42c9311c"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.relaxed.cluster.shared::cluster.b64`。 编译期标签 `sem_relaxed`, `scope_cluster`, `space_cluster`。 数据或立即数 `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L187)

<a id="w-8829e740057bd84e"></a> **`mbarrier_arrive`** 选择 `mbarrier.arrive.relaxed.cluster.shared::cluster.b64`。 编译期标签 `sem_relaxed`, `scope_cluster`, `space_cluster`。 数据或立即数 `uint64_t* addr`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst#L203)

<a id="mbarrier-arrive-expect-tx"></a>

## mbarrier_arrive_expect_tx

同一次到达登记预计完成的 transaction bytes；以后由 complete_tx 与到达计数共同推进 phase。 固定 CCCL 87686768 有 6 个重载，4 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h 的具体定义共同选签名。

<a id="w-8bc4bdfeedb54b92"></a> **`mbarrier_arrive_expect_tx`** 选择 `mbarrier.arrive.expect_tx.release.cta.shared::cta.b64`。 编译期标签 `sem_release`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& tx_count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst#L13)

<a id="w-66fc381fa72184b0"></a> **`mbarrier_arrive_expect_tx`** 选择 `mbarrier.arrive.expect_tx.release.cluster.shared::cta.b64`。 编译期标签 `sem_release`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& tx_count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst#L29)

<a id="w-47a96adbd04d22db"></a> **`mbarrier_arrive_expect_tx`** 选择 `mbarrier.arrive.expect_tx.release.cluster.shared::cluster.b64`。 编译期标签 `sem_release`, `scope_cluster`, `space_cluster`。 数据或立即数 `uint64_t* addr`, `const uint32_t& tx_count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst#L45)

<a id="w-13e1063da8a701f8"></a> **`mbarrier_arrive_expect_tx`** 选择 `mbarrier.arrive.expect_tx.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& txCount`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst#L61)

<a id="w-3c9188660e0e01ee"></a> **`mbarrier_arrive_expect_tx`** 选择 `mbarrier.arrive.expect_tx.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& txCount`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst#L77)

<a id="w-202b5b2e311185b1"></a> **`mbarrier_arrive_expect_tx`** 选择 `mbarrier.arrive.expect_tx.relaxed.cluster.shared::cluster.b64`。 编译期标签 `sem_relaxed`, `scope_cluster`, `space_cluster`。 数据或立即数 `uint64_t* addr`, `const uint32_t& txCount`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst#L93)

<a id="mbarrier-arrive-no-complete"></a>

## mbarrier_arrive_no_complete

到达但不得使该 phase 完成；调用者须保证计数条件。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_no_complete.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_no_complete.h 的具体定义共同选签名。

<a id="w-d5ec114f219982d5"></a> **`mbarrier_arrive_no_complete`** 选择 `mbarrier.arrive.noComplete.shared.b64`。 数据或立即数 `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 7.0，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_no_complete.rst#L10)

<a id="mbarrier-expect-tx"></a>

## mbarrier_expect_tx

给 barrier 的当前 phase 增加预计的 transaction 计数。 固定 CCCL 87686768 有 4 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_expect_tx.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_expect_tx.h 的具体定义共同选签名。

<a id="w-d974ee12db7a15b2"></a> **`mbarrier_expect_tx`** 选择 `mbarrier.expect_tx.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `uint32_t txCount`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_expect_tx.rst#L13)

<a id="w-c079d8c176925580"></a> **`mbarrier_expect_tx`** 选择 `mbarrier.expect_tx.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`, `space_shared`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `uint32_t txCount`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_expect_tx.rst#L29)

<a id="w-87dc4ac0b1164ccd"></a> **`mbarrier_expect_tx`** 选择 `mbarrier.expect_tx.relaxed.cta.shared::cluster.b64`。 编译期标签 `sem_relaxed`, `space_cluster`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `uint32_t txCount`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_expect_tx.rst#L45)

<a id="w-0c32c0cdd26bf15d"></a> **`mbarrier_expect_tx`** 选择 `mbarrier.expect_tx.relaxed.cluster.shared::cluster.b64`。 编译期标签 `sem_relaxed`, `space_cluster`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `uint32_t txCount`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_expect_tx.rst#L61)

<a id="mbarrier-init"></a>

## mbarrier_init

在 shared 位置以 expected arrivals 初始化 barrier。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_init.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_init.h 的具体定义共同选签名。

<a id="w-2feb7554987ce895"></a> **`mbarrier_init`** 选择 `mbarrier.init.shared.b64`。 数据或立即数 `uint64_t* addr`, `const uint32_t& count`。 该版生成文档给出 PTX ISA 7.0，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_init.rst#L10)

<a id="mbarrier-inval"></a>

## mbarrier_inval

使 barrier 对象失效以便再利用这块存储；先完成在飞使用。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_inval.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_inval.h 的具体定义共同选签名。

<a id="w-4277ac115f5695dd"></a> **`mbarrier_inval`** 选择 `mbarrier.inval.shared.b64`。 数据或立即数 `uint64_t* addr`。 该版生成文档给出 PTX ISA 7.0，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_inval.rst#L10)

<a id="mbarrier-test-wait"></a>

## mbarrier_test_wait

用 state token 测试对应 phase 是否完成。 固定 CCCL 87686768 有 5 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h 的具体定义共同选签名。

<a id="w-5f442fb8630b5e56"></a> **`mbarrier_test_wait`** 选择 `mbarrier.test_wait.shared.b64`。 数据或立即数 `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 7.0，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait.rst#L10)

<a id="w-3494c945f3bece18"></a> **`mbarrier_test_wait`** 选择 `mbarrier.test_wait.acquire.cta.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait.rst#L22)

<a id="w-99cf2fda3c261622"></a> **`mbarrier_test_wait`** 选择 `mbarrier.test_wait.acquire.cluster.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait.rst#L36)

<a id="w-18a95aef733521cb"></a> **`mbarrier_test_wait`** 选择 `mbarrier.test_wait.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait.rst#L50)

<a id="w-394bc64740f909e3"></a> **`mbarrier_test_wait`** 选择 `mbarrier.test_wait.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait.rst#L64)

<a id="mbarrier-test-wait-parity"></a>

## mbarrier_test_wait_parity

以 parity 代替 state token 测试 phase；保存本轮目标奇偶。 固定 CCCL 87686768 有 5 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait_parity.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h 的具体定义共同选签名。

<a id="w-6ee13f56be9c067b"></a> **`mbarrier_test_wait_parity`** 选择 `mbarrier.test_wait.parity.shared.b64`。 数据或立即数 `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 7.1，目标 `SM_80`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait_parity.rst#L10)

<a id="w-42f75d649b23b5f8"></a> **`mbarrier_test_wait_parity`** 选择 `mbarrier.test_wait.parity.acquire.cta.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait_parity.rst#L22)

<a id="w-1accf96c4c03e9fd"></a> **`mbarrier_test_wait_parity`** 选择 `mbarrier.test_wait.parity.acquire.cluster.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait_parity.rst#L36)

<a id="w-27a74795008128f4"></a> **`mbarrier_test_wait_parity`** 选择 `mbarrier.test_wait.parity.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait_parity.rst#L50)

<a id="w-43c76cce1de962d6"></a> **`mbarrier_test_wait_parity`** 选择 `mbarrier.test_wait.parity.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait_parity.rst#L64)

<a id="mbarrier-try-wait"></a>

## mbarrier_try_wait

用 state token 尝试等待，返回谓词；调用者按返回值判断是否完成。 固定 CCCL 87686768 有 10 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h 的具体定义共同选签名。

<a id="w-7d0ae3dc5d54a03d"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.shared::cta.b64`。 数据或立即数 `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L10)

<a id="w-c6214878deffabf0"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.shared::cta.b64`。 数据或立即数 `uint64_t* addr`, `const uint64_t& state`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L20)

<a id="w-6a5d1f11dcba2dc3"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.acquire.cta.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L33)

<a id="w-a04a3944d279a559"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.acquire.cluster.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L47)

<a id="w-b2fd1b04014a2590"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.acquire.cta.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L61)

<a id="w-af577512bf47e69c"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.acquire.cluster.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L76)

<a id="w-2492da7b3ed5c255"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L91)

<a id="w-6b4654dcfb6ed521"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L106)

<a id="w-6dea70c261477850"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L121)

<a id="w-ebce14d35b4570d4"></a> **`mbarrier_try_wait`** 选择 `mbarrier.try_wait.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint64_t& state`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst#L135)

<a id="mbarrier-try-wait-parity"></a>

## mbarrier_try_wait_parity

按 phase parity 尝试等待；某些重载可带 suspend hint。 固定 CCCL 87686768 有 10 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h 的具体定义共同选签名。

<a id="w-370d005deaeaf3a7"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.shared::cta.b64`。 数据或立即数 `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L10)

<a id="w-9e5116e341ae9e19"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.shared::cta.b64`。 数据或立即数 `uint64_t* addr`, `const uint32_t& phaseParity`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L20)

<a id="w-b2c25304ef6fb892"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.acquire.cta.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L33)

<a id="w-6a2093d06ca1e482"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.acquire.cluster.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L47)

<a id="w-4e19783397a449cd"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.acquire.cta.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L61)

<a id="w-2c14a00a14d96de2"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.acquire.cluster.shared::cta.b64`。 编译期标签 `sem_acquire`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L76)

<a id="w-0b05633e182c641f"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L91)

<a id="w-fe5a88bf0eecd274"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`, `const uint32_t& suspendTimeHint`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L106)

<a id="w-ea1632334a870f74"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.relaxed.cta.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L121)

<a id="w-3e3b1644e41f8b2b"></a> **`mbarrier_try_wait_parity`** 选择 `mbarrier.try_wait.parity.relaxed.cluster.shared::cta.b64`。 编译期标签 `sem_relaxed`。 数据或立即数 `scope_t<Scope> scope`, `uint64_t* addr`, `const uint32_t& phaseParity`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst#L135)

<a id="multimem-ld-reduce"></a>

## multimem_ld_reduce

从 multimem 地址对应的多处存储加载并按 op 归约为一个值。 固定 CCCL 87686768 有 162 个重载，36 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h 的具体定义共同选签名。

[按签名选择 multimem_ld_reduce 的精确变体](multimem-ld-reduce-typed-operands.md)。

<a id="multimem-red"></a>

## multimem_red

对 multimem 地址所关联的各位置执行指定 reduction，不返回旧值。 固定 CCCL 87686768 有 144 个重载，18 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/multimem_red.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h 的具体定义共同选签名。

[按签名选择 multimem_red 的精确变体](multimem-red-typed-operands.md)。

<a id="multimem-st"></a>

## multimem_st

将相同数据写入该 multimem 地址关联的各存储位置。 固定 CCCL 87686768 有 18 个重载，4 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/multimem_st.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h 的具体定义共同选签名。

<a id="w-d71c2949ae264a9e"></a> **`multimem_st`** 选择 `multimem.st.weak.global.b32`。 编译期标签 `sem_weak`。 数据或立即数 `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L11)

<a id="w-300d765c6c34aa4a"></a> **`multimem_st`** 选择 `multimem.st.relaxed.cta.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L24)

<a id="w-a39e7d0c38b0880f"></a> **`multimem_st`** 选择 `multimem.st.relaxed.cluster.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L38)

<a id="w-f73b0365466893ff"></a> **`multimem_st`** 选择 `multimem.st.relaxed.gpu.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L52)

<a id="w-526ffd65d7f7e476"></a> **`multimem_st`** 选择 `multimem.st.relaxed.sys.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L66)

<a id="w-37343992a50dd3cf"></a> **`multimem_st`** 选择 `multimem.st.release.cta.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L80)

<a id="w-d5aa277ec2c70f3c"></a> **`multimem_st`** 选择 `multimem.st.release.cluster.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L94)

<a id="w-9d9570bdcdd693b2"></a> **`multimem_st`** 选择 `multimem.st.release.gpu.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L108)

<a id="w-74ae04fa2743defe"></a> **`multimem_st`** 选择 `multimem.st.release.sys.global.b32`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B32* addr`, `B32 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L122)

<a id="w-810b9753fbce481b"></a> **`multimem_st`** 选择 `multimem.st.weak.global.b64`。 编译期标签 `sem_weak`。 数据或立即数 `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L135)

<a id="w-131d77389e080389"></a> **`multimem_st`** 选择 `multimem.st.relaxed.cta.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L148)

<a id="w-d6fe3f8f6ebbde2f"></a> **`multimem_st`** 选择 `multimem.st.relaxed.cluster.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L162)

<a id="w-d322406808b2347f"></a> **`multimem_st`** 选择 `multimem.st.relaxed.gpu.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L176)

<a id="w-8d2ae979d6cbec7c"></a> **`multimem_st`** 选择 `multimem.st.relaxed.sys.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L190)

<a id="w-fb8f513cd29030be"></a> **`multimem_st`** 选择 `multimem.st.release.cta.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L204)

<a id="w-7bd7a98f08caa1c8"></a> **`multimem_st`** 选择 `multimem.st.release.cluster.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L218)

<a id="w-d96a64dbb99ef859"></a> **`multimem_st`** 选择 `multimem.st.release.gpu.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L232)

<a id="w-1c876ba4b7ccd2ed"></a> **`multimem_st`** 选择 `multimem.st.release.sys.global.b64`。 数据或立即数 `sem_t<Sem> sem`, `scope_t<Scope> scope`, `B64* addr`, `B64 val`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/multimem_st.rst#L246)

<a id="prmt"></a>

## prmt

按 selector 从两个输入选择字节并排列，特殊 mode 对 selector 有不同解释。 固定 CCCL 87686768 有 7 个重载，7 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/prmt.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h 的具体定义共同选签名。

<a id="w-8cc21ac63d53838d"></a> **`prmt`** 选择 `prmt.b32`。 数据或立即数 `B32 a_reg`, `B32 b_reg`, `uint32_t c_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/prmt.rst#L10)

<a id="w-93ad63a50e175cdc"></a> **`prmt_f4e`** 选择 `prmt.b32.f4e`。 数据或立即数 `B32 a_reg`, `B32 b_reg`, `uint32_t c_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/prmt.rst#L21)

<a id="w-cff1a40aebe3fad0"></a> **`prmt_b4e`** 选择 `prmt.b32.b4e`。 数据或立即数 `B32 a_reg`, `B32 b_reg`, `uint32_t c_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/prmt.rst#L32)

<a id="w-e7816b4dc89bf990"></a> **`prmt_rc8`** 选择 `prmt.b32.rc8`。 数据或立即数 `B32 a_reg`, `B32 b_reg`, `uint32_t c_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/prmt.rst#L43)

<a id="w-c83ec6b16c4c7a6d"></a> **`prmt_ecl`** 选择 `prmt.b32.ecl`。 数据或立即数 `B32 a_reg`, `B32 b_reg`, `uint32_t c_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/prmt.rst#L54)

<a id="w-3b734af03ffda016"></a> **`prmt_ecr`** 选择 `prmt.b32.ecr`。 数据或立即数 `B32 a_reg`, `B32 b_reg`, `uint32_t c_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/prmt.rst#L65)

<a id="w-8f987fb564e11a6f"></a> **`prmt_rc16`** 选择 `prmt.b32.rc16`。 数据或立即数 `B32 a_reg`, `B32 b_reg`, `uint32_t c_reg`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/prmt.rst#L76)

<a id="red-async"></a>

## red_async

异步 reduction 更新远端 shared 地址，按所选类型、算子、barrier 完成。 固定 CCCL 87686768 有 13 个重载，13 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/red_async.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h 的具体定义共同选签名。

<a id="w-c1f8ac3082c46c76"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.inc.u32`。 编译期标签 `op_inc`。 数据或立即数 `uint32_t* dest`, `const uint32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L12)

<a id="w-15695d1f59f6dd18"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.dec.u32`。 编译期标签 `op_dec`。 数据或立即数 `uint32_t* dest`, `const uint32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L26)

<a id="w-af867b74eccdcdae"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.min.u32`。 编译期标签 `op_min`。 数据或立即数 `uint32_t* dest`, `const uint32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L40)

<a id="w-13c87fc97d5bfb3b"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.max.u32`。 编译期标签 `op_max`。 数据或立即数 `uint32_t* dest`, `const uint32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L54)

<a id="w-3c7802068b0412c4"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.add.u32`。 编译期标签 `op_add`。 数据或立即数 `uint32_t* dest`, `const uint32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L68)

<a id="w-f139a873b1670f85"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.min.s32`。 编译期标签 `op_min`。 数据或立即数 `int32_t* dest`, `const int32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L82)

<a id="w-863bd8cc873cf2b7"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.max.s32`。 编译期标签 `op_max`。 数据或立即数 `int32_t* dest`, `const int32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L96)

<a id="w-0d909d08e69ceb75"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.add.s32`。 编译期标签 `op_add`。 数据或立即数 `int32_t* dest`, `const int32_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L110)

<a id="w-bd9afe77b9ddf154"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.and.b32`。 编译期标签 `op_and_op`。 数据或立即数 `B32* dest`, `const B32& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L124)

<a id="w-dbbdd31dcef44b02"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.or.b32`。 编译期标签 `op_or_op`。 数据或立即数 `B32* dest`, `const B32& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L138)

<a id="w-b6835fb6dc2ea7f6"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.xor.b32`。 编译期标签 `op_xor_op`。 数据或立即数 `B32* dest`, `const B32& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L152)

<a id="w-b9909437f3b36aaf"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.add.u64`。 编译期标签 `op_add`。 数据或立即数 `uint64_t* dest`, `const uint64_t& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L166)

<a id="w-b9b7e479f1f6d1f6"></a> **`red_async`** 选择 `red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx::bytes.add.u64`。 编译期标签 `op_add`。 数据或立即数 `int64_t* dest`, `const int64_t& value`, `int64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/red_async.rst#L179)

<a id="setmaxnreg"></a>

## setmaxnreg

warpgroup 集体调整寄存器额度；inc/dec 影响其余 warpgroup 可分配量。 固定 CCCL 87686768 有 2 个重载，22 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/setmaxnreg.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/setmaxnreg.h 的具体定义共同选签名。

<a id="w-aa3b4f7f9a0dc4dc"></a> **`setmaxnreg_inc`** 选择 `setmaxnreg.inc.sync.aligned.u32`。 数据或立即数 `n32_t<N32> imm_reg_count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f,SM_120a,SM_120f,SM_121a,SM_121f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/setmaxnreg.rst#L10)

<a id="w-05b497ac67e3499c"></a> **`setmaxnreg_dec`** 选择 `setmaxnreg.dec.sync.aligned.u32`。 数据或立即数 `n32_t<N32> imm_reg_count`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_90a,SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f,SM_120a,SM_120f,SM_121a,SM_121f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/setmaxnreg.rst#L19)

<a id="shl"></a>

## shl

按位宽和 shift amount 向左移位。 固定 CCCL 87686768 有 3 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/shl.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/shl.h 的具体定义共同选签名。

<a id="w-ef76bae566f7ee61"></a> **`shl`** 选择 `shl.b16`。 数据或立即数 `B16 a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shl.rst#L10)

<a id="w-81c52f1b2811e568"></a> **`shl`** 选择 `shl.b32`。 数据或立即数 `B32 a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shl.rst#L20)

<a id="w-ddb5c2f57d63d39e"></a> **`shl`** 选择 `shl.b64`。 数据或立即数 `B64 a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shl.rst#L30)

<a id="shr"></a>

## shr

右移时按元素有/无符号选择算术或逻辑填充。 固定 CCCL 87686768 有 6 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/shr.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/shr.h 的具体定义共同选签名。

<a id="w-799d7dbf008c7c52"></a> **`shr`** 选择 `shr.b16`。 数据或立即数 `B16 a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shr.rst#L10)

<a id="w-fdb254a56b7f2fee"></a> **`shr`** 选择 `shr.b32`。 数据或立即数 `B32 a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shr.rst#L20)

<a id="w-bcb26a18fe354b94"></a> **`shr`** 选择 `shr.b64`。 数据或立即数 `B64 a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shr.rst#L30)

<a id="w-49fc26907c76503c"></a> **`shr`** 选择 `shr.s16`。 数据或立即数 `int16_t a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shr.rst#L40)

<a id="w-ab076290c6171cbe"></a> **`shr`** 选择 `shr.s32`。 数据或立即数 `int32_t a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shr.rst#L50)

<a id="w-97485fcbb5115548"></a> **`shr`** 选择 `shr.s64`。 数据或立即数 `int64_t a_reg`, `uint32_t b_reg`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/shr.rst#L60)

<a id="st"></a>

## st

显式 store 按地址空间、策略、大小写入；cache hint 不提供额外正确性同步。 固定 CCCL 87686768 有 48 个重载，48 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/st.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/st.h 的具体定义共同选签名。

[按签名选择 st 的精确变体](st-typed-operands.md)。

<a id="st-async"></a>

## st_async

异步 cluster-shared store 与具名 shared mbarrier 完成机制配对。 固定 CCCL 87686768 有 5 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/st_async.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/st_async.h 的具体定义共同选签名。

<a id="w-7b036dbe1b78bf02"></a> **`st_async`** 选择 `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.b32`。 数据或立即数 `Type* addr`, `const Type& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st_async.rst#L11)

<a id="w-712511a1182f4cdc"></a> **`st_async`** 选择 `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.b64`。 数据或立即数 `Type* addr`, `const Type& value`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st_async.rst#L23)

<a id="w-26c50abbfcb62b06"></a> **`st_async`** 选择 `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v2.b32`。 数据或立即数 `Type* addr`, `const Type (&value)[2]`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st_async.rst#L35)

<a id="w-aad921529364ba71"></a> **`st_async`** 选择 `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v2.b64`。 数据或立即数 `Type* addr`, `const Type (&value)[2]`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st_async.rst#L47)

<a id="w-c31d1c877604d17e"></a> **`st_async`** 选择 `st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.v4.b32`。 数据或立即数 `B32* addr`, `const B32 (&value)[4]`, `uint64_t* remote_bar`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st_async.rst#L58)

<a id="st-bulk"></a>

## st_bulk

以立即/指令约束的值批量写指定范围，核地址空间、字节数及对齐。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/st_bulk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/st_bulk.h 的具体定义共同选签名。

<a id="w-42a7706af9926f10"></a> **`st_bulk`** 选择 `st.bulk.weak.shared::cta`。 数据或立即数 `void* addr`, `uint64_t size`, `n32_t<N32> initval`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/st_bulk.rst#L10)

<a id="tcgen05-alloc"></a>

## tcgen05_alloc

对整个参与 warp 分配或归还 TMEM 列；group::2 的两侧参与要求见 PTX issue-granularity。 固定 CCCL 87686768 有 6 个重载，36 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_alloc.h 的具体定义共同选签名。

<a id="w-da79883e128145c7"></a> **`tcgen05_alloc`** 选择 `tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint32_t* dst`, `const uint32_t& nCols`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst#L11)

<a id="w-e3b5b0995cd82a50"></a> **`tcgen05_alloc`** 选择 `tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint32_t* dst`, `const uint32_t& nCols`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst#L23)

<a id="w-3dccc3fd76659c85"></a> **`tcgen05_dealloc`** 选择 `tcgen05.dealloc.cta_group::1.sync.aligned.b32`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint32_t taddr`, `const uint32_t& nCols`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst#L35)

<a id="w-9670d5c3ce624764"></a> **`tcgen05_dealloc`** 选择 `tcgen05.dealloc.cta_group::2.sync.aligned.b32`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint32_t taddr`, `const uint32_t& nCols`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst#L47)

<a id="w-f2b58bda788bc84f"></a> **`tcgen05_relinquish_alloc_permit`** 选择 `tcgen05.relinquish_alloc_permit.cta_group::1.sync.aligned`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst#L59)

<a id="w-4fd464a3d794f390"></a> **`tcgen05_relinquish_alloc_permit`** 选择 `tcgen05.relinquish_alloc_permit.cta_group::2.sync.aligned`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst#L69)

<a id="tcgen05-commit"></a>

## tcgen05_commit

让 barrier 跟踪同发起线程、同 CTA group 的先前支持的 tcgen 异步操作。 固定 CCCL 87686768 有 4 个重载，24 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_commit.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_commit.h 的具体定义共同选签名。

<a id="w-08d3b5b0caa70bdf"></a> **`tcgen05_commit`** 选择 `tcgen05.commit.cta_group::1.mbarrier::arrive::one.shared::cluster.b64`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_commit.rst#L11)

<a id="w-4e9514a2606cd71d"></a> **`tcgen05_commit`** 选择 `tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.b64`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint64_t* smem_bar`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_commit.rst#L22)

<a id="w-03d6225f3285d23d"></a> **`tcgen05_commit_multicast`** 选择 `tcgen05.commit.cta_group::1.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint64_t* smem_bar`, `uint16_t ctaMask`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_commit.rst#L33)

<a id="w-6adee767f813bce0"></a> **`tcgen05_commit_multicast`** 选择 `tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint64_t* smem_bar`, `uint16_t ctaMask`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_commit.rst#L45)

<a id="tcgen05-cp"></a>

## tcgen05_cp

把 shared 描述符指定的数据按特定 shape/投影方式异步复制到 TMEM。 固定 CCCL 87686768 有 36 个重载，216 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_cp.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h 的具体定义共同选签名。

[按签名选择 tcgen05_cp 的精确变体](tcgen05-cp-typed-operands.md)。

<a id="tcgen05-fence"></a>

## tcgen05_fence

before/after_thread_sync 配合实际线程同步，建立 tcgen 与线程间的顺序。 固定 CCCL 87686768 有 2 个重载，12 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_fence.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_fence.h 的具体定义共同选签名。

<a id="w-961b8b0441b8a67b"></a> **`tcgen05_fence_before_thread_sync`** 选择 `tcgen05.fence::before_thread_sync`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_fence.rst#L10)

<a id="w-475fd7a7368dfd25"></a> **`tcgen05_fence_after_thread_sync`** 选择 `tcgen05.fence::after_thread_sync`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_fence.rst#L18)

<a id="tcgen05-ld"></a>

## tcgen05_ld

从 TMEM 指定 datapath/列映射读寄存器，shape、重复数及 pack 改变结果寄存器数量。 固定 CCCL 87686768 有 186 个重载，892 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_ld.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h 的具体定义共同选签名。

[按签名选择 tcgen05_ld 的精确变体](tcgen05-ld-typed-operands.md)。

<a id="tcgen05-mma"></a>

## tcgen05_mma

CTA group、kind、A 的 shared/TMEM 表示、scale 与 collector 共同选择 MMA overload；D 在 TMEM。 固定 CCCL 87686768 有 208 个重载，944 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_mma.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h 的具体定义共同选签名。

[按签名选择 tcgen05_mma 的精确变体](tcgen05-mma-typed-operands.md)。

<a id="tcgen05-mma-ws"></a>

## tcgen05_mma_ws

warp-specialized MMA 的 B collector 选择 b0…b3 并跟踪其生命周期，采用本指令族的 group/kind 限制。 固定 CCCL 87686768 有 256 个重载，1280 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_mma_ws.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h 的具体定义共同选签名。

[按签名选择 tcgen05_mma_ws 的精确变体](tcgen05-mma-ws-typed-operands.md)。

<a id="tcgen05-shift"></a>

## tcgen05_shift

独立移动 TMEM 数据行，按方向和 group 操作；不同于嵌入 MMA 的 .ashift。 固定 CCCL 87686768 有 2 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_shift.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_shift.h 的具体定义共同选签名。

<a id="w-c9d9a44dfea1ed71"></a> **`tcgen05_shift_down`** 选择 `tcgen05.shift.cta_group::1.down`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint32_t taddr`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_103a,SM_110a`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_shift.rst#L11)

<a id="w-deca715b1797d168"></a> **`tcgen05_shift_down`** 选择 `tcgen05.shift.cta_group::2.down`。 数据或立即数 `cta_group_t<Cta_Group> cta_group`, `uint32_t taddr`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_103a,SM_110a`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_shift.rst#L22)

<a id="tcgen05-st"></a>

## tcgen05_st

从寄存器写入 TMEM，按 shape 和 unpack/重复数分配输入寄存器。 固定 CCCL 87686768 有 74 个重载，444 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_st.h 的具体定义共同选签名。

<a id="w-ec8b3a4f10cf662c"></a> **`tcgen05_st_16x64b`** 选择 `tcgen05.st.sync.aligned.16x64b.x{R}.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64, 128；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L10)

<a id="w-f999c378fd8f9493"></a> **`tcgen05_st_16x64b_unpack_16b`** 选择 `tcgen05.st.sync.aligned.16x64b.x{R}.unpack::16b.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64, 128；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L20)

<a id="w-2daf8492bf48d838"></a> **`tcgen05_st_16x128b`** 选择 `tcgen05.st.sync.aligned.16x128b.x{R}.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L170)

<a id="w-4fc674550ffd38d3"></a> **`tcgen05_st_16x128b_unpack_16b`** 选择 `tcgen05.st.sync.aligned.16x128b.x{R}.unpack::16b.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L180)

<a id="w-cd12e820763f8ca8"></a> **`tcgen05_st_16x256b`** 选择 `tcgen05.st.sync.aligned.16x256b.x{R}.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L310)

<a id="w-97b3a8dd578b6f69"></a> **`tcgen05_st_16x256b_unpack_16b`** 选择 `tcgen05.st.sync.aligned.16x256b.x{R}.unpack::16b.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L320)

<a id="w-e7995aa7571a7a58"></a> **`tcgen05_st_32x32b`** 选择 `tcgen05.st.sync.aligned.32x32b.x{R}.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64, 128；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L430)

<a id="w-a1f2e47e15561c1b"></a> **`tcgen05_st_32x32b_unpack_16b`** 选择 `tcgen05.st.sync.aligned.32x32b.x{R}.unpack::16b.b32`。 数据或立即数 `uint32_t taddr`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64, 128；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L440)

<a id="w-10960576e81f2536"></a> **`tcgen05_st_16x32bx2`** 选择 `tcgen05.st.sync.aligned.16x32bx2.x{R}.b32`。 数据或立即数 `uint32_t taddr`, `n32_t<N32> immHalfSplitoff`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64, 128；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L590)

<a id="w-a05ca3e162a3a649"></a> **`tcgen05_st_16x32bx2_unpack_16b`** 选择 `tcgen05.st.sync.aligned.16x32bx2.x{R}.unpack::16b.b32`。 数据或立即数 `uint32_t taddr`, `n32_t<N32> immHalfSplitoff`, `const B32 (&values)[R]`。 此签名组的 R 可取 1, 2, 4, 8, 16, 32, 64, 128；数组长度与重复形态匹配。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst#L601)

<a id="tcgen05-wait"></a>

## tcgen05_wait

wait::ld 或 wait::st 等特定 TMEM 读/写的完成，再使用寄存器或重用位置。 固定 CCCL 87686768 有 2 个重载，12 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_wait.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_wait.h 的具体定义共同选签名。

<a id="w-000b6e792203e0be"></a> **`tcgen05_wait_ld`** 选择 `tcgen05.wait::ld.sync.aligned`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_wait.rst#L10)

<a id="w-d44f2a922db2dece"></a> **`tcgen05_wait_st`** 选择 `tcgen05.wait::st.sync.aligned`。 该版生成文档给出 PTX ISA 8.6，目标 `SM_100a,SM_100f,SM_103a,SM_103f,SM_110a,SM_110f`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tcgen05_wait.rst#L18)

<a id="tensormap-cp-fenceproxy"></a>

## tensormap_cp_fenceproxy

拷贝 tensor-map descriptor 并执行 tensor-map proxy fence；核 src/目的地址空间和 scope。 固定 CCCL 87686768 有 4 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tensormap_cp_fenceproxy.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tensormap_cp_fenceproxy.h 的具体定义共同选签名。

<a id="w-45e2c347fabbdf42"></a> **`tensormap_cp_fenceproxy`** 选择 `tensormap.cp_fenceproxy.global.shared::cta.tensormap::generic.release.cta.sync.aligned`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`, `void* dst`, `const void* src`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tensormap_cp_fenceproxy.rst#L12)

<a id="w-f0735d2a19b92fd8"></a> **`tensormap_cp_fenceproxy`** 选择 `tensormap.cp_fenceproxy.global.shared::cta.tensormap::generic.release.cluster.sync.aligned`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`, `void* dst`, `const void* src`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tensormap_cp_fenceproxy.rst#L27)

<a id="w-680fff67a71b826f"></a> **`tensormap_cp_fenceproxy`** 选择 `tensormap.cp_fenceproxy.global.shared::cta.tensormap::generic.release.gpu.sync.aligned`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`, `void* dst`, `const void* src`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tensormap_cp_fenceproxy.rst#L42)

<a id="w-468a41695e254ad2"></a> **`tensormap_cp_fenceproxy`** 选择 `tensormap.cp_fenceproxy.global.shared::cta.tensormap::generic.release.sys.sync.aligned`。 编译期标签 `sem_release`。 数据或立即数 `scope_t<Scope> scope`, `void* dst`, `const void* src`, `n32_t<N32> size`。 该版生成文档给出 PTX ISA 8.3，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/tensormap_cp_fenceproxy.rst#L57)

<a id="tensormap-replace"></a>

## tensormap_replace

按字段替换 tensor map 的地址、尺寸、stride 等，无关字段不改；新描述符的可见性另需协议。 固定 CCCL 87686768 有 24 个重载，262 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tensormap_replace.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tensormap_replace.h 的具体定义共同选签名。

[按签名选择 tensormap_replace 的精确变体](tensormap-replace-typed-operands.md)。

<a id="trap"></a>

## trap

执行设备 trap，在相应 launch 的错误状态中诊断。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/trap.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/trap.h 的具体定义共同选签名。

[返回 GPU Wiki 目录](../../README.md#by-problem)

<a id="w-18beacadeb5780dc"></a> **`trap`** 选择 `trap`。 该版生成文档给出 PTX ISA 1.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/trap.rst#L10)
