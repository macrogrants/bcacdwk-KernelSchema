# PORTABLE mma · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_tmem_a_collector_a_fill`

<a id="gate-40f0976e6114877a"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3333 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3333)

<a id="gate-59b3573998ccaacd"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 3332 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3332)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_tmem_a_collector_a_lastuse`

<a id="gate-03753135d18e0c4f"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5373 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5373)

<a id="gate-76dbe73e358f2fa3"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 5372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5372)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_tmem_a_collector_a_use`

<a id="gate-89c1fdc5c01e2599"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4353)

<a id="gate-6d891e1f64c1326f"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 4352 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4352)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x`

<a id="gate-beb1c78350391db0"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1450 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1450)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_collector_a_discard`

<a id="gate-720e45dbebaefa1f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5526 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5526)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_collector_a_fill`

<a id="gate-6afd268fbfa67e35"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2466 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2466)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_collector_a_lastuse`

<a id="gate-5fd7de12df6d4481"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4506 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4506)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_collector_a_use`

<a id="gate-3e5b70e588fe25bf"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3486 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3486)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_tmem_a`

<a id="gate-382083f6119c02b9"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1958 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1958)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_tmem_a_collector_a_discard`

<a id="gate-f9c51c89fadcf516"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 6036 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L6036)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_tmem_a_collector_a_fill`

<a id="gate-37afbd1927a9360f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2976 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2976)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_tmem_a_collector_a_lastuse`

<a id="gate-c2381b45d5f14f0a"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5016 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5016)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_1x_tmem_a_collector_a_use`

<a id="gate-7886dc3905bd74ac"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3996 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3996)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2_tmem_a`

<a id="gate-b5d94c1715ee6144"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2038 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2038)

<a id="gate-dd8059d110880370"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 2037 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2037)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2_tmem_a_collector_a_discard`

<a id="gate-c5fcc511735f426a"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 6116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L6116)

<a id="gate-90fd01a1cb473f32"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 6115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L6115)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2_tmem_a_collector_a_fill`

<a id="gate-bd947032e27a8ac4"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3056 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3056)

<a id="gate-c92851f6164297ec"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 3055 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3055)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2_tmem_a_collector_a_lastuse`

<a id="gate-9180b72311be4c00"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5096 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5096)

<a id="gate-b29559267bfb30cb"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 5095 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5095)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2_tmem_a_collector_a_use`

<a id="gate-4a9f50cd34ceb5c7"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4076 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4076)

<a id="gate-f1d2e813bec8f20c"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 4075 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4075)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2x`

<a id="gate-c0b5911c85e31400"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1530 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1530)

<a id="gate-03cdce071e072724"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 1529 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1529)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2x_collector_a_discard`

<a id="gate-f2831d754f7f566b"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5606 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5606)

<a id="gate-1ab585f7c0d7d153"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 5605 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5605)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2x_collector_a_fill`

<a id="gate-d5c113ae3f7a1254"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2546 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2546)

<a id="gate-d3efe664c2f3ba1d"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 2545 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2545)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2x_collector_a_lastuse`

<a id="gate-c40a09ea11ea51d6"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4586 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4586)

<a id="gate-e2db8b1af82a8c06"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 4585 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4585)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_2x_collector_a_use`

<a id="gate-24ca1622e955e1a2"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3566 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3566)

<a id="gate-2f40e5f7b9b8344f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 3565 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3565)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x`

<a id="gate-c81962488e39f926"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1646 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1646)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_collector_a_discard`

<a id="gate-75637b6aa0de9e0f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5722 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5722)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_collector_a_fill`

<a id="gate-9c7af8ba4ed46016"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2662 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2662)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_collector_a_lastuse`

<a id="gate-ae974e29e6972bf3"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4702 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4702)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_collector_a_use`

<a id="gate-5e25716364353be0"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3682 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3682)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_tmem_a`

<a id="gate-1071927dfc33b50c"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2154)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_tmem_a_collector_a_discard`

<a id="gate-cc88976238c407f5"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 6232 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L6232)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_tmem_a_collector_a_fill`

<a id="gate-5f3014d491c69319"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3172)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_tmem_a_collector_a_lastuse`

<a id="gate-d663852004dc0323"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5212)

## tcgen05_mma · `::tcgen05_mma_block_scale_vec_4x_tmem_a_collector_a_use`

<a id="gate-f591e4a9b79cde7f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4192)

## tcgen05_mma · `::tcgen05_mma_tmem_a`

<a id="gate-fb37b45f04b09920"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1180)

<a id="gate-3c345deec86f0cc3"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1284 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1284)

<a id="gate-7f0b173ea0e77f64"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）。 [cccl@87686768 第 743 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L743)

<a id="gate-49d18d5cf6379c00"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）。 [cccl@87686768 第 827 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L827)

<a id="gate-4116d28cf6bbf45f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）。 [cccl@87686768 第 1179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1179)

<a id="gate-b8197d104198d75f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 919 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L919)

<a id="gate-efe979f3eefb94b8"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1039 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1039)

<a id="gate-57a4ef44479b84f6"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1283 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1283)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b0_discard`

<a id="gate-ab28a9786dac1981"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1297 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1297)

<a id="gate-4998448351a7d4eb"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1403 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1403)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b0_fill`

<a id="gate-652a893167545a96"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L37)

<a id="gate-a54272a132dffbe7"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L143)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b0_lastuse`

<a id="gate-e47c52620714f3d5"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 877 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L877)

<a id="gate-a30c883a76e1464d"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 983 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L983)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b0_use`

<a id="gate-fb25a8747f154df3"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 457 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L457)

<a id="gate-bd89aa98bbeae6df"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 563 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L563)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b1_discard`

<a id="gate-58128bbbf280ce3b"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2977 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2977)

<a id="gate-4aaeea73e06454e6"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3083 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3083)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b1_fill`

<a id="gate-aa82b7ff76cc1f45"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1717 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1717)

<a id="gate-d0c1005c9dd69190"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1823 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1823)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b1_lastuse`

<a id="gate-14ee9bae5bbd8195"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2557 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2557)

<a id="gate-9bd0a06c371c1542"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2663 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2663)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b1_use`

<a id="gate-0f1e7f7e0f8a53f4"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2137)

<a id="gate-aab57e6b3a5757b8"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2243)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b2_discard`

<a id="gate-4648ed44af812857"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4657 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4657)

<a id="gate-c88204881b2a5998"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4763 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4763)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b2_fill`

<a id="gate-c714bd7cbcd0df3f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3397 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3397)

<a id="gate-4721930010d25ba6"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3503 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3503)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b2_lastuse`

<a id="gate-4f22b072e1127186"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4237 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4237)

<a id="gate-203ba77bb0f5c720"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4343 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4343)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b2_use`

<a id="gate-27c002b1263b962a"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3817 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3817)

<a id="gate-34558bc3cb1dcb5a"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3923 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3923)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b3_discard`

<a id="gate-9b769d1e44524fdd"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 6337 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L6337)

<a id="gate-55239006855e879a"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 6443 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L6443)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b3_fill`

<a id="gate-ee985aadcd36a5a2"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 5077 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L5077)

<a id="gate-c8f90733e614efe8"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 5183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L5183)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b3_lastuse`

<a id="gate-1f8e721e699f3ac5"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 5917 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L5917)

<a id="gate-40ef2a06103b1199"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 6023 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L6023)

## tcgen05_mma_ws · `::tcgen05_mma_ws_collector_b3_use`

<a id="gate-125d9f12d9cc7615"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 5497 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L5497)

<a id="gate-6c5a70cef788f61d"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 5603 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L5603)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b0_discard`

<a id="gate-0185c0f9e6996c38"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1507 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1507)

<a id="gate-aa8670e5f9372746"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1613 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1613)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b0_fill`

<a id="gate-4b51c96e567535c7"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 247 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L247)

<a id="gate-7ed317f5e9296c77"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L353)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b0_lastuse`

<a id="gate-a6141c838fe43b78"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1087 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1087)

<a id="gate-62a23516e3708728"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1193 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1193)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b0_use`

<a id="gate-7d0a371af7077d7d"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 667 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L667)

<a id="gate-65be01cf00a4df98"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 773 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L773)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b1_discard`

<a id="gate-6c967d20aa4e845d"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3187)

<a id="gate-26804b4319f39e39"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3293 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3293)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b1_fill`

<a id="gate-012dab7736c58120"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 1927 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L1927)

<a id="gate-4b5944f1c1b4b19e"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2033 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2033)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b1_lastuse`

<a id="gate-ce6a59199e164c10"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2767 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2767)

<a id="gate-7de5e8ba9a385816"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2873 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2873)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b1_use`

<a id="gate-74441f51d04bfce5"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2347 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2347)

<a id="gate-cdf0d9a634d6b2da"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 2453 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L2453)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b2_discard`

<a id="gate-a4dca5dd92bc20d4"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4867 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4867)

<a id="gate-c3d674aff19b2a76"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4973 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4973)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b2_fill`

<a id="gate-3430a620919f32ba"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3607 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3607)

<a id="gate-746347a39f42ddd6"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 3713 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L3713)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b2_lastuse`

<a id="gate-bac762c56f95f9f1"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4447 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4447)

<a id="gate-8cc8d3f82a0d3bea"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4553 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4553)

## tcgen05_mma_ws · `::tcgen05_mma_ws_tmem_a_collector_b2_use`

<a id="gate-ea94eb1604c73699"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4027 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4027)

<a id="gate-170888997fe2c043"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 4133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h#L4133)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
