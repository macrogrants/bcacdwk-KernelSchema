# PORTABLE nccl · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## all_gather · `RunWorkColl<ncclFuncAllGather, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIMPLE>::Scatterer::operator()`

<a id="gate-e7047bfbaa4c5e56"></a> 以下任选一项：（`MaxDsts` 最大为 `1`）；（`MaxSrcs` 最大为 `1`）。 [nccl@1933fdd6 第 412 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L412)

<a id="gate-5733784fc55c648b"></a> `SlicePerChunk` 必须等于 `1`。 [nccl@1933fdd6 第 411 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L411)

## all_gather · `RunWorkColl<ncclFuncAllGather, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::Scatterer::operator()`

<a id="gate-983183e4c0a29503"></a> 以下任选一项：（`MaxDsts` 最大为 `1`）；（`MaxSrcs` 最大为 `1`）。 [nccl@1933fdd6 第 189 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L189)

<a id="gate-163712c777bbeb35"></a> `SlicePerChunk` 必须等于 `1`。 [nccl@1933fdd6 第 188 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L188)

## bitops · `::alignDown`

<a id="gate-081067fd03c2f12c"></a> `T 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 94 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L94)

## bitops · `::alignUp`

<a id="gate-669e0675136b825f"></a> `T 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 82 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L82)

## bitops · `::countOneBits`

<a id="gate-ae1d8b21bfbbfe54"></a> 当 `编译分支 __CUDA_ARCH__，条件分支 (sizeof(Int) <= sizeof(unsigned int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `unsigned long long 的字节数`。 [nccl@1933fdd6 第 226 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L226)

<a id="gate-83dd79f03fd9c6c7"></a> 当 `编译分支 __CUDA_ARCH__，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `unsigned long long 的字节数`。 [nccl@1933fdd6 第 237 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L237)

## bitops · `::firstOneBit`

<a id="gate-7f33f42316def0b3"></a> 当 `编译分支 __CUDA_ARCH__，条件分支 (sizeof(Int) <= sizeof(int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `long long 的字节数`。 [nccl@1933fdd6 第 253 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L253)

<a id="gate-4cbe09e124813fc8"></a> 当 `编译分支 __CUDA_ARCH__，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(long))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `long long 的字节数`。 [nccl@1933fdd6 第 263 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L263)

## bitops · `::log2Down`

<a id="gate-6ea675d6c9f4cdd4"></a> 当 `编译分支 __CUDA_ARCH__，条件分支 (sizeof(Int) <= sizeof(int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `long long 的字节数`。 [nccl@1933fdd6 第 287 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L287)

<a id="gate-1b1e0642602981f9"></a> 当 `编译分支 __CUDA_ARCH__，前项的 else 分支，条件分支 (x == 0)，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `unsigned long long 的字节数`。 [nccl@1933fdd6 第 302 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L302)

## bitops · `::log2Up`

<a id="gate-ee349d941b0efaaf"></a> 当 `编译分支 __CUDA_ARCH__，条件分支 (sizeof(Int) <= sizeof(int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `long long 的字节数`。 [nccl@1933fdd6 第 320 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L320)

<a id="gate-e482d24e3715bc11"></a> 当 `编译分支 __CUDA_ARCH__，前项的 else 分支，条件分支 (x == 0)，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `unsigned long long 的字节数`。 [nccl@1933fdd6 第 335 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L335)

## bitops · `::reverseBits`

<a id="gate-93e6d8c443c1454f"></a> 当 `编译分支 __CUDA_ARCH__，条件分支 (sizeof(Int) <= sizeof(unsigned int))，前项的 else 分支，条件分支 (sizeof(Int) <= sizeof(unsigned long long))，前项的 else 分支` 生效时，`Int 的字节数` 最大为 `unsigned long long 的字节数`。 [nccl@1933fdd6 第 397 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L397)

## bitops · `::reverseSubBits`

<a id="gate-8caee77be2bdf037"></a> 当 `条件分支 (nSubBits >= 16 && 8*sizeof(UInt) == nSubBits)` 生效时，`8*UInt 的字节数` 最大为 `64`。 [nccl@1933fdd6 第 360 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/bitops.h#L360)

## coll_net · `::recvSetup`

<a id="gate-937b18818b175de2"></a> `collNetRecvConnectInfo 的字节数` 最大为 `struct ncclConnect 的字节数`。 [nccl@1933fdd6 第 202 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L202)

## coll_net · `::sendProxyConnect`

<a id="gate-b4b62d7720a021d1"></a> `collNetSendConnectInfo 的字节数` 最大为 `struct ncclConnect 的字节数`。 [nccl@1933fdd6 第 465 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L465)

## coll_net · `collNetRecvConnectInfo`

<a id="gate-e86704978e9d9311"></a> `collNetRecvConnectInfo 的字节数` 最大为 `CONNECT_SIZE`。 [nccl@1933fdd6 第 26 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L26)

## coll_net · `collNetSendConnectInfo`

<a id="gate-64f477b33a36685b"></a> `collNetSendConnectInfo 的字节数` 最大为 `CONNECT_SIZE`。 [nccl@1933fdd6 第 32 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/coll_net.cc#L32)

## comm · `ncclIntruQueue`

<a id="gate-87648de793a2afe4"></a> `offsetof(struct ncclComm, endMagic)` 必须等于 `struct ncclComm 的字节数 - uint64_t 的字节数`。 [nccl@1933fdd6 第 792 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/comm.h#L792)

<a id="gate-a2c233e536844c79"></a> `offsetof(struct ncclComm, startMagic)` 必须等于 `0`。 [nccl@1933fdd6 第 791 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/comm.h#L791)

## common · `::ncclKernelMain`

<a id="gate-741f264f8c437462"></a> `ncclDevChannel 的字节数` 最大为 `16*WARP_SIZE`。 [nccl@1933fdd6 第 385 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common.h#L385)

<a id="gate-4e04113a5e20f070"></a> `ncclKernelComm 的字节数` 最大为 `16*WARP_SIZE`。 [nccl@1933fdd6 第 377 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common.h#L377)

## common_kernel · `::reduceCopy`

<a id="gate-936632a6c91edb81"></a> 同时满足：（`MultimemSrcs` 最大为 `MinSrcs`）；（`MultimemDsts` 最大为 `MinDsts`）。 [nccl@1933fdd6 第 217 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common_kernel.h#L217)

## coop · `::ncclCoopBcast`

<a id="gate-0a2e48fb3722930b"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，`T 的字节数` 最大为 `sizeof(*ncclCoopBcast_Cta_stash())`。 [nccl@1933fdd6 第 258 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/coop.h#L258)

<a id="gate-9546ad981921e597"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，`T 的字节数` 最大为 `sizeof(ncclCoopBcast_WarpSpan_stash()[0])`。 [nccl@1933fdd6 第 244 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/coop.h#L244)

## coop · `ncclCoopAny::get_vtable`

<a id="gate-5de31194cf6566d7"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，`alignof(Impl)` 最大为 `alignof(Storage)`。 [nccl@1933fdd6 第 44 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/coop.h#L44)

<a id="gate-0f3daf1a866ae0d0"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，`Impl 的字节数` 最大为 `Storage 的字节数`。 [nccl@1933fdd6 第 43 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/coop.h#L43)

## data_ops · `::accumulateLoads`

<a id="gate-be7764a00aeeb59a"></a> `Acc 的字节数/Elt 的字节数` 必须等于 `AccPack 的字节数/EltPack 的字节数`。 [nccl@1933fdd6 第 156 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/data_ops.cuh#L156)

## data_ops · `::copy`

<a id="gate-fc36364e82614199"></a> `DstT 的字节数` 最大为 `SrcT 的字节数`。 [nccl@1933fdd6 第 526 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/data_ops.cuh#L526)

## data_ops · `::reduceBatch`

<a id="gate-aaa7731b0a0a5c5b"></a> `SrcT 的字节数` 最大为 `DstT 的字节数`。 [nccl@1933fdd6 第 241 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/data_ops.cuh#L241)

## data_ops · `::reduceMultimemBatch`

<a id="gate-c0ff2a8834b3c48f"></a> `SrcT 的字节数` 最大为 `DstT 的字节数`。 [nccl@1933fdd6 第 363 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/data_ops.cuh#L363)

<a id="gate-0ea9f6a8c4523361"></a> `SrcT_1 的字节数` 必须等于 `SrcT 的字节数`。 [nccl@1933fdd6 第 362 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/data_ops.cuh#L362)

## devcomm_v22902 · `devcomm_v22902`

<a id="gate-7e5745b6563c95cb"></a> `ncclGinType_t_v22902 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 19 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L19)

## devcomm_v22902 · `ncclCommProperties_v22902`

<a id="gate-40dddd3cdf901dfa"></a> `offsetof(struct ncclCommProperties_v22902, ginType)` 必须等于 `34`。 [nccl@1933fdd6 第 35 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L35)

<a id="gate-9f5f9ea172d92e3e"></a> `struct ncclCommProperties_v22902 的字节数` 必须等于 `40`。 [nccl@1933fdd6 第 36 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L36)

## devcomm_v22902 · `ncclWindow_vidmem_v22902`

<a id="gate-2141fc7faf6a7af8"></a> `offsetof(struct ncclDevComm_v22902, ginContextCount)` 必须等于 `136`。 [nccl@1933fdd6 第 77 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L77)

<a id="gate-3a1669de067e972b"></a> `offsetof(struct ncclDevComm_v22902, ginCounterBase)` 必须等于 `184`。 [nccl@1933fdd6 第 82 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L82)

<a id="gate-1becb988b5946aeb"></a> `offsetof(struct ncclDevComm_v22902, ginCounterCount)` 必须等于 `188`。 [nccl@1933fdd6 第 83 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L83)

<a id="gate-4290b968dae9c6b4"></a> `offsetof(struct ncclDevComm_v22902, ginHandles)` 必须等于 `144`。 [nccl@1933fdd6 第 79 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L79)

<a id="gate-277dc46312442ff8"></a> `offsetof(struct ncclDevComm_v22902, ginNetDeviceTypes)` 必须等于 `137`。 [nccl@1933fdd6 第 78 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L78)

<a id="gate-552a391cadcda136"></a> `offsetof(struct ncclDevComm_v22902, ginSignalBase)` 必须等于 `176`。 [nccl@1933fdd6 第 80 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L80)

<a id="gate-48efb09acfed5533"></a> `offsetof(struct ncclDevComm_v22902, ginSignalCount)` 必须等于 `180`。 [nccl@1933fdd6 第 81 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L81)

<a id="gate-fbc14a38659d1ee4"></a> `offsetof(struct ncclDevComm_v22902, ginSignalShadows)` 必须等于 `192`。 [nccl@1933fdd6 第 84 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L84)

<a id="gate-81e11263dee7510a"></a> `offsetof(struct ncclDevComm_v22902, lsaBarrier)` 必须等于 `120`。 [nccl@1933fdd6 第 75 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L75)

<a id="gate-644e4fe6d8efc4f1"></a> `offsetof(struct ncclDevComm_v22902, lsaMultimem)` 必须等于 `112`。 [nccl@1933fdd6 第 74 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L74)

<a id="gate-5dc1a3b0489d5899"></a> `offsetof(struct ncclDevComm_v22902, lsaRank)` 必须等于 `12`。 [nccl@1933fdd6 第 68 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L68)

<a id="gate-6e82dd4eb45fe462"></a> `offsetof(struct ncclDevComm_v22902, lsaSize)` 必须等于 `16`。 [nccl@1933fdd6 第 69 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L69)

<a id="gate-68770783ec4d0c05"></a> `offsetof(struct ncclDevComm_v22902, lsaSize_rcp32)` 必须等于 `20`。 [nccl@1933fdd6 第 70 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L70)

<a id="gate-15b379c36cc29009"></a> `offsetof(struct ncclDevComm_v22902, nRanks)` 必须等于 `4`。 [nccl@1933fdd6 第 66 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L66)

<a id="gate-3b307959b6bd8aec"></a> `offsetof(struct ncclDevComm_v22902, nRanks_rcp32)` 必须等于 `8`。 [nccl@1933fdd6 第 67 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L67)

<a id="gate-d31eedd25d31b99e"></a> `offsetof(struct ncclDevComm_v22902, railGinBarrier)` 必须等于 `128`。 [nccl@1933fdd6 第 76 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L76)

<a id="gate-822a5f9d38066a03"></a> `offsetof(struct ncclDevComm_v22902, rank)` 必须等于 `0`。 [nccl@1933fdd6 第 65 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L65)

<a id="gate-7070effb6fbced23"></a> `offsetof(struct ncclDevComm_v22902, resourceWindow)` 必须等于 `32`。 [nccl@1933fdd6 第 72 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L72)

<a id="gate-98664b0daeaf49b8"></a> `offsetof(struct ncclDevComm_v22902, resourceWindow_inlined)` 必须等于 `40`。 [nccl@1933fdd6 第 73 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L73)

<a id="gate-db8583806b043359"></a> `offsetof(struct ncclDevComm_v22902, windowTable)` 必须等于 `24`。 [nccl@1933fdd6 第 71 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L71)

<a id="gate-c258b46e9861c510"></a> `struct ncclDevComm_v22902 的字节数` 必须等于 `200`。 [nccl@1933fdd6 第 85 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/devcomm/devcomm_v22902.cc#L85)

## device · `ncclDevRedOpFull`

<a id="gate-b653fb93725594d8"></a> `NCCL_LL_CLEAN_MASK` 可被 `NCCL_STEPS` 整除。 [nccl@1933fdd6 第 105 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/device.h#L105)

## enqueue · `::uploadWork`

<a id="gate-95203f1ecd901fd0"></a> 当 `编译分支 (__cplusplus >= 201103L) &#124;&#124; (defined(_MSC_VER) && _MSVC_LANG >= 201103L)，前项的 else 分支` 生效时，`16` 最大为 `alignof(max_align_t)`。 [nccl@1933fdd6 第 1243 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1243)

## gin_proxy · `ncclGinCpuProxyRequest`

<a id="gate-ba13b430bf51b6ef"></a> `ncclGinCpuProxyRequest 的字节数` 最大为 `ncclGinRequest_t 的字节数`。 [nccl@1933fdd6 第 26 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/gin/proxy/gin_proxy.h#L26)

## hybrid_ep · `::G2S_warp_group_device_function`

<a id="gate-0f4dcef800d7bc7f"></a> `MAX_NUM_OF_TOKENS_PER_RANK` 可被 `NUM_OF_TOKENS_PER_CHUNK` 整除。 [nccl@1933fdd6 第 1077 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1077)

<a id="gate-897274cb39df4546"></a> `NUM_OF_TOKENS_PER_CHUNK % rdma_to_attn_map_load_t 的字节数` 必须等于 `0`。 [nccl@1933fdd6 第 1076 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1076)

<a id="gate-2fffcb25ec383e87"></a> `bool 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 1075 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1075)

## hybrid_ep · `::N2N_warp_group_device_function`

<a id="gate-7b57d687adc610c4"></a> `INTER_NODE_GROUP::size()` 最小为 `NUM_LSA_TEAMS - 1`。 [nccl@1933fdd6 第 923 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L923)

<a id="gate-5926c0cee579a5d3"></a> `MAX_NUM_OF_TOKENS_PER_RANK` 可被 `NUM_OF_TOKENS_PER_CHUNK` 整除。 [nccl@1933fdd6 第 925 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L925)

<a id="gate-12c7ab511e42061f"></a> `NUM_OF_TOKENS_PER_CHUNK` 可被 `32` 整除。 [nccl@1933fdd6 第 924 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L924)

## hybrid_ep · `::S2G_warp_group_device_function`

<a id="gate-5506183d362034fa"></a> `NUM_OF_IN_FLIGHT_S2G` 必须小于 `STAGES_PER_PIPELINE`。 [nccl@1933fdd6 第 1284 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1284)

<a id="gate-b6be5c571f9b4597"></a> `NUM_OF_TOKENS_PER_CHUNK % rdma_to_attn_map_load_t 的字节数` 必须等于 `0`。 [nccl@1933fdd6 第 1287 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1287)

<a id="gate-3701fcd21b9482c8"></a> `bool 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 1286 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1286)

## hybrid_ep · `::__launch_bounds__`

<a id="gate-fef536bba6d941d1"></a> 当 `条件分支 (NUM_LSA_TEAMS != 1)` 生效时，`INTER_NODE_G2S_GROUP::size()` 必须等于 `32`。 [nccl@1933fdd6 第 3789 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3789)

<a id="gate-9b41a6f0c2fd62c2"></a> 当 `条件分支 (NUM_LSA_TEAMS != 1)` 生效时，同时满足：（`INTER_NODE_GROUP::size()` 可被 `32` 整除）；（`INTER_NODE_GROUP::size()` 最大为 `64`）。 [nccl@1933fdd6 第 3630 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3630)

<a id="gate-4a7b148c3f999fff"></a> 当 `条件分支 (NUM_LSA_TEAMS != 1)` 生效时，`INTRA_NODE_G2S_GROUP::size()` 必须等于 `32`。 [nccl@1933fdd6 第 3788 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3788)

<a id="gate-81f5f974320f01d6"></a> `LSA_TEAM_SIZE` 最大为 `WARP_SIZE`。 [nccl@1933fdd6 第 4024 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4024)

<a id="gate-4b6b8d7834c359f0"></a> `MAX_NUM_OF_TOKENS_PER_RANK` 可被 `NUM_OF_TOKENS_PER_CHUNK` 整除。 [nccl@1933fdd6 第 3796 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3796)

<a id="gate-104ecc0da208c627"></a> `NUM_OF_STAGES` 可被 `NUM_PIPELINES` 整除。 [nccl@1933fdd6 第 3633 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L3633)

## hybrid_ep · `::inter_node_G2S_warp_group_device_function`

<a id="gate-439de712634491d2"></a> 当 `条件分支 (NUM_LSA_TEAMS == 1)，前项的 else 分支，条件分支 (NUM_LSA_TEAMS > 1)` 生效时，`NUM_LSA_TEAMS` 最大为 `33`。 [nccl@1933fdd6 第 2782 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2782)

<a id="gate-d56f28e912539151"></a> `NUM_OF_STAGES_G2S % INTER_NODE_G2S_GROUP::warp_size()` 必须等于 `0`。 [nccl@1933fdd6 第 2454 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2454)

<a id="gate-5be2a8badfbfb9f3"></a> `NUM_OF_TOKENS_PER_CHUNK` 可被 `NUM_OF_TOKENS_PER_GROUP` 整除。 [nccl@1933fdd6 第 2458 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2458)

<a id="gate-b665a29dfa768ab4"></a> `bool 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 2461 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2461)

## hybrid_ep · `::inter_node_N2N_warp_group_device_function`

<a id="gate-9c79a28f9779d82d"></a> `INTER_NODE_RDMA_GROUP::size()` 必须等于 `32`。 [nccl@1933fdd6 第 2210 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2210)

<a id="gate-d65762602d55a98a"></a> `INTER_NODE_RDMA_GROUP::size()` 最小为 `NUM_LSA_TEAMS - 1`。 [nccl@1933fdd6 第 2211 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2211)

<a id="gate-81688192cb6f52e2"></a> `NUM_OF_TOKENS_PER_CHUNK % INTER_NODE_RDMA_GROUP::size()` 必须等于 `0`。 [nccl@1933fdd6 第 2212 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2212)

<a id="gate-02eefb9182baf3d1"></a> `NUM_OF_TOKENS_PER_CHUNK % rdma_to_attn_map_load_t 的字节数` 必须等于 `0`。 [nccl@1933fdd6 第 2213 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2213)

<a id="gate-b86f5e27861dea11"></a> `bool 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 2209 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2209)

## hybrid_ep · `::inter_node_red_warp_group_device_function`

<a id="gate-453c0e5d640eab39"></a> `INTER_NODE_RED_GROUP::warp_size()` 可被 `NUM_OF_DATA_PIPELINE_PER_BLOCK` 整除。 [nccl@1933fdd6 第 2907 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2907)

<a id="gate-3bfdd82c58c29329"></a> `NUM_OF_STAGES_G2S` 可被 `NUM_OF_DATA_PIPELINE_PER_BLOCK` 整除。 [nccl@1933fdd6 第 2912 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2912)

<a id="gate-50d129efcc2742f3"></a> `NUM_OF_STAGES_S2G` 可被 `NUM_OF_DATA_PIPELINE_PER_BLOCK` 整除。 [nccl@1933fdd6 第 2915 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2915)

<a id="gate-4213de1652af4843"></a> `NUM_OF_TOKENS_PER_CHUNK` 可被 `NUM_OF_TOKENS_PER_GROUP` 整除。 [nccl@1933fdd6 第 2919 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2919)

<a id="gate-52cf21edabde210c"></a> `bool 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 2922 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L2922)

## hybrid_ep · `::intra_node_G2S_warp_group_device_function`

<a id="gate-eee68cf4fcc1add4"></a> `bool 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 1498 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1498)

## hybrid_ep · `::intra_node_red_warp_group_device_function`

<a id="gate-b2c3c846be304fca"></a> `NUM_OF_TOKENS_PER_CHUNK % rdma_to_attn_map_load_t 的字节数` 必须等于 `0`。 [nccl@1933fdd6 第 1671 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1671)

<a id="gate-8518251ac6363d3b"></a> `bool 的字节数` 必须等于 `1`。 [nccl@1933fdd6 第 1670 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L1670)

## hybrid_ep · `hybrid_ep`

<a id="gate-44154aafe12d82b8"></a> `(COMBINE_REG_HEAD_HIDDEN_DIM % 2)` 必须等于 `0`。 [nccl@1933fdd6 第 29 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L29)

<a id="gate-0e62e678ae8a8982"></a> `COMBINE_REG_HEAD_HIDDEN_DIM` 最大为 `MAX_HIDDEN_DIM`。 [nccl@1933fdd6 第 31 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L31)

## hybrid_ep · `hybrid_ep::combine`

<a id="gate-371b06cf3fbe3789"></a> `INTER_NODE_G2S_GROUP::warp_size()` 必须等于 `NUM_OF_DATA_PIPELINE_PER_BLOCK`。 [nccl@1933fdd6 第 4576 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4576)

## init · `::commAlloc`

<a id="gate-017038d34918f092"></a> `MAXCHANNELS` 最大为 `*comm->connectRecv 的字节数*8`。 [nccl@1933fdd6 第 526 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L526)

<a id="gate-18ae40ef3dc73297"></a> `MAXCHANNELS` 最大为 `*comm->connectSend 的字节数*8`。 [nccl@1933fdd6 第 525 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L525)

## multimem__funcs · `LoadImpl::run`

<a id="gate-cd0c9510eab2cc80"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 __CUDA_ARCH__ < 900，前项的 else 分支` 生效时，`UseMultimem` 必须为假。 [nccl@1933fdd6 第 38 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L38)

<a id="gate-7e931a07c025f5f9"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，以下任选一项：（`UseMultimem` 必须为假）；（同时满足：（`PackEltType`、`int8_t` 必须不满足“类型相同”）；（`PackEltType`、`uint8_t` 必须不满足“类型相同”））。 [nccl@1933fdd6 第 29 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L29)

<a id="gate-b0f781157bcc4d2c"></a> 当 `编译分支 NCCL_CHECK_CUDACC` 生效时，以下任选一项：（`UseMultimem` 必须为假）；（`RedOp`、`OpSum<PackEltType>` 必须满足“类型相同”）。 [nccl@1933fdd6 第 27 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/multimem__funcs.h#L27)

## net · `ncclSharedNetComms`

<a id="gate-72cd56b61f75ba12"></a> `NCCL_STEPS` 最大为 `NCCL_NET_MAX_REQUESTS`。 [nccl@1933fdd6 第 1245 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L1245)

## net · `net`

<a id="gate-a66249541fda077e"></a> `ncclNetHandle_t 的字节数` 最大为 `CONNECT_SIZE`。 [nccl@1933fdd6 第 23 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L23)

## net · `setupReq`

<a id="gate-9f17cc979956785e"></a> `ncclNetHandle_t 的字节数 + int 的字节数` 最大为 `CONNECT_SIZE`。 [nccl@1933fdd6 第 187 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net.cc#L187)

## net_socket · `::ncclNetSocketListen`

<a id="gate-069ef3947de134c2"></a> `struct ncclNetSocketHandle 的字节数` 最大为 `NCCL_NET_HANDLE_MAXSIZE`。 [nccl@1933fdd6 第 410 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_socket.cc#L410)

## p2p · `::p2pRecvSetup`

<a id="gate-b8aede0dceafa4c9"></a> `struct p2pConnectInfo 的字节数` 最大为 `struct ncclConnect 的字节数`。 [nccl@1933fdd6 第 464 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L464)

## p2p · `::p2pSendSetup`

<a id="gate-f7a2cc356d57063d"></a> `struct p2pConnectInfo 的字节数` 最大为 `struct ncclConnect 的字节数`。 [nccl@1933fdd6 第 394 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L394)

## p2p · `ncclP2pBuff`

<a id="gate-4acfc85cf71155c2"></a> `struct p2pConnectInfo 的字节数` 最大为 `CONNECT_SIZE`。 [nccl@1933fdd6 第 41 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L41)

## p2p · `ncclRecvMem`

<a id="gate-92c8ff043ff4ce11"></a> `p2pConnectInfo 的字节数` 最大为 `CONNECT_SIZE`。 [nccl@1933fdd6 第 73 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L73)

## prims_simple · `::if`

<a id="gate-eb912e65a8793f83"></a> 同时满足：（`MaxSend` 最大为 `ThreadPerSync`）；（`MaxRecv` 最大为 `ThreadPerSync`）。 [nccl@1933fdd6 第 611 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_simple.h#L611)

[返回PORTABLE nccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
