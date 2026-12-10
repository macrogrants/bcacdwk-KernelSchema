# PORTABLE nccl · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## proxy · `ncclProxyArgs`

<a id="gate-5d25b7c634e09ef6"></a> `2*NCCL_MAX_DEV_WORK_P2P_PER_BATCH` 最大为 `MAXCHANNELS`。 [nccl@1933fdd6 第 55 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/proxy.h#L55)

## sendrecv · `RunWorkBatch<ncclFuncSendRecv, T, RedOp, NCCL_ALGO_RING, NCCL_PROTO_SIMPLE>`

<a id="gate-d6cec0fce9fe7097"></a> `T 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 14 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/sendrecv.h#L14)

## shm · `::shmRecvSetup`

<a id="gate-31c1c14c96668713"></a> `struct shmConnectInfo 的字节数` 最大为 `struct ncclConnect 的字节数`。 [nccl@1933fdd6 第 143 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/shm.cc#L143)

## shm · `::shmSendSetup`

<a id="gate-dba749b44d6fe82d"></a> `struct shmConnectInfo 的字节数` 最大为 `struct ncclConnect 的字节数`。 [nccl@1933fdd6 第 109 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/shm.cc#L109)

## sym_kernels · `::kernelMask_user`

<a id="gate-e3e9ed4b728d4dec"></a> 当 `条件分支 (got == -1u)，条件分支 (name == nullptr &#124;&#124; strcmp(name, "^") == 0)` 生效时，`(int)ncclSymkKernelId_Count` 必须小于 `32`。 [nccl@1933fdd6 第 129 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/sym_kernels.cc#L129)

## unpack · `::ncclNetDeviceUnpackInner`

<a id="gate-b4a47ebb92798048"></a> 当 `编译分支 NET_DEVICE_UNPACK_H` 生效时，`ncclShmemScratchWarpSize()` 最小为 `WARP_SHM_SIZE`。 [nccl@1933fdd6 第 228 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/network/unpack/unpack.h#L228)

## utility · `::alignDown`

<a id="gate-a3da5f5c46358912"></a> 当 `编译分支 __cplusplus` 生效时，`T 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 169 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/utility.h#L169)

## utility · `::alignUp`

<a id="gate-a75a0907ddbb8ff9"></a> 当 `编译分支 __cplusplus` 生效时，`T 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 154 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/utility.h#L154)

## utility · `::declval`

<a id="gate-fda92af12cd9778c"></a> 当 `编译分支 __cplusplus` 生效时，`T 的字节数` 必须不同于 `T 的字节数`。 [nccl@1933fdd6 第 112 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/utility.h#L112)

## utility · `::rollingLessEq`

<a id="gate-d5344e3addacada3"></a> 当 `编译分支 __cplusplus` 生效时，`Uint(0)` 必须小于 `Uint(-1)`。 [nccl@1933fdd6 第 193 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/utility.h#L193)

## utils · `ncclIntruAddressMap`

<a id="gate-6ede9ad98b558fa2"></a> `Key 的字节数` 最大为 `uintptr_t 的字节数`。 [nccl@1933fdd6 第 635 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/utils.h#L635)

## vector__funcs · `::EltPack<T, n> reducePack`

<a id="gate-576413f16168c1ed"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，`(n & (n - 1))` 必须等于 `0`。 [nccl@1933fdd6 第 750 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L750)

## vector__funcs · `::EltPack<Y, n> castPack`

<a id="gate-de48af5732dec3a9"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，`(n & (n - 1))` 必须等于 `0`。 [nccl@1933fdd6 第 407 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L407)

## vector__funcs · `::EltPack<uint8_t, n> reducePack`

<a id="gate-c6cfbe2337a3f359"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，`(n & (n - 1))` 必须等于 `0`。 [nccl@1933fdd6 第 794 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/vector__funcs.h#L794)

[返回PORTABLE nccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
