# PORTABLE copy · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## reduce_copy__funcs · `::ncclLsaReduceSumCopy`

<a id="gate-9001e881d0274a57"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1045 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1045)

## reduce_copy__funcs · `::ncclLsaReduceSumLsaCopy`

<a id="gate-ab8ceaf4d9b80e8e"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 823 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L823)

## reduce_copy__funcs · `::ncclLsaReduceSumMultimemCopy`

<a id="gate-8b29be5510203d7a"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 831 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L831)

<a id="gate-05f00843c580cad6"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1077 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1077)

<a id="gate-5c4b9dc1bc65b810"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1085 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1085)

## reduce_copy__funcs · `::ncclMultimemCopy`

<a id="gate-a243f48c97470856"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 971 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L971)

<a id="gate-d20e2bfd0f922209"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 979 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L979)

<a id="gate-cf1c766dc3420afb"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 987 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L987)

## reduce_copy__funcs · `::ncclMultimemReduceSum`

<a id="gate-ee119f793ab2c73d"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 890 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L890)

<a id="gate-1ad06d6ea336793c"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 898 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L898)

<a id="gate-b14ff8e9ee55e553"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 905 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L905)

## reduce_copy__funcs · `::ncclMultimemReduceSumCopy`

<a id="gate-2a0b699929f23abe"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1053 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1053)

<a id="gate-59b0796873de21bf"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1061 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1061)

<a id="gate-b5f01ec2191c97d1"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1069 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1069)

## reduce_copy__funcs · `::ncclMultimemReduceSumLsaCopy`

<a id="gate-2e4dceaf2d945193"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 839 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L839)

<a id="gate-7c389ba2686c82a1"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1093 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1093)

<a id="gate-5b48fcf753b9b5e9"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 1101 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L1101)

## reduce_copy__funcs · `::ncclMultimemReduceSumMultimemCopy`

<a id="gate-b11ff2fe94c58d91"></a> 当 `编译分支 NCCL_CHECK_CUDACC，编译分支 defined(__CUDACC_EXTENDED_LAMBDA__)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [nccl@1933fdd6 第 847 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__funcs.h#L847)

## reduce_copy__impl · `::reduceCopyLoopCoreImpl`

<a id="gate-20f6c90c33aca36a"></a> 当 `编译分支 NCCL_CHECK_CUDACC && defined(__CUDACC_EXTENDED_LAMBDA__)` 生效时，以下任选一项：（`SINGLE_SRC` 必须为假）；（`UNROLL_SOURCE` 必须等于 `1`）。 [nccl@1933fdd6 第 37 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/reduce_copy__impl.h#L37)

[返回PORTABLE copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
