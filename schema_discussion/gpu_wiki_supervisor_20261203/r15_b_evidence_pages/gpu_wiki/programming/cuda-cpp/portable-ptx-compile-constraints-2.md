# PORTABLE ptx · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## ld · `::ld_L2_256B`

<a id="gate-061c001889d105ec"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L160)

<a id="gate-e4757c97621bcf53"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 216 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L216)

<a id="gate-7e68707a5cd4ac50"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L48)

## ld · `::ld_L2_cache_hint`

<a id="gate-b428d5865cba526e"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 609 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L609)

<a id="gate-b4e0ff3135d1a8e3"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 411 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L411)

<a id="gate-a110397ef71ebb68"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 681 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L681)

<a id="gate-66918d3cbdbdbb03"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 477 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L477)

<a id="gate-093553a84ee650e6"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 543 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L543)

<a id="gate-4b0a8f4cae58e8e4"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 345 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L345)

## ld · `::ld_L2_cache_hint_L2_256B`

<a id="gate-0c87e1dfe579e2b6"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 645 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L645)

<a id="gate-d986b27bd6c791b7"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 444 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L444)

<a id="gate-2cd8a2e6429ec971"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 510 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L510)

<a id="gate-ec5fbf627bdd3073"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 576 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L576)

<a id="gate-4411c76c37d74134"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 378 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L378)

## ld · `::ld_nc`

<a id="gate-745d6847f9b73f71"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 3012 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3012)

<a id="gate-eaf80ceca3f3b7b4"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 2844 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2844)

<a id="gate-547008b17a0aec5d"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 3080 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3080)

<a id="gate-a3ef132ebf535a62"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 2900 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2900)

<a id="gate-ea42b9d416326ff2"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2956 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2956)

<a id="gate-79277d6d21af2f2c"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 2788 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2788)

## ld · `::ld_nc_L1_evict_first`

<a id="gate-c169dec807638842"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 3704 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3704)

<a id="gate-2bb5a2f8143a3e15"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 3536 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3536)

<a id="gate-2a813ece143d207d"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 3772 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3772)

<a id="gate-090f6f0e7f3d23d0"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 3592 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3592)

<a id="gate-5c481974e3f5c3e7"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 3648 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3648)

<a id="gate-bd636c7a0e142bff"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 3480 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3480)

## ld · `::ld_nc_L1_evict_first_L2_256B`

<a id="gate-f3ea1142e7333d02"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 3738 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3738)

<a id="gate-7c191ff9a547872c"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 3564 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3564)

<a id="gate-e6572e90d9bdffe2"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 3620 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3620)

<a id="gate-3b16f3d4d9e3591f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 3676 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3676)

<a id="gate-733e2632523b4ce4"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 3508 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3508)

## ld · `::ld_nc_L1_evict_first_L2_cache_hint`

<a id="gate-a0ce7da8215085ea"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 4069 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4069)

<a id="gate-9794418df508c448"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 3871 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3871)

<a id="gate-962eb3b4aa60618e"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 4141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4141)

<a id="gate-caa8ec2e5110e9ce"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 3937 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3937)

<a id="gate-956d87788ab402c4"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 4003 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4003)

<a id="gate-74f9c0f2156016ab"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 3805 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3805)

## ld · `::ld_nc_L1_evict_first_L2_cache_hint_L2_256B`

<a id="gate-e71650d624b5129a"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 4105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4105)

<a id="gate-e5f80f83aa7d555c"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 3904 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3904)

<a id="gate-7721b444b2f09593"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 3970 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3970)

<a id="gate-9c2f12b52f959127"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 4036 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4036)

<a id="gate-34e0b29a26d2de0f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 3838 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3838)

## ld · `::ld_nc_L1_evict_last`

<a id="gate-317e6f744459f2ab"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 4396 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4396)

<a id="gate-704f8114643e4b6e"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 4228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4228)

<a id="gate-d7efdf06e142eb87"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 4464 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4464)

<a id="gate-966a71cda7580549"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 4284 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4284)

<a id="gate-a1a78339c4e4bf51"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 4340 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4340)

<a id="gate-d0f9890a464a4d46"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 4172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4172)

## ld · `::ld_nc_L1_evict_last_L2_256B`

<a id="gate-282b35a0a0d50bad"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 4430 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4430)

<a id="gate-8a8e0f7821d84bad"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 4256 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4256)

<a id="gate-ebc2e4230f87d2d9"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 4312 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4312)

<a id="gate-99ccbfe83092b38a"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 4368 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4368)

<a id="gate-583bcf1430ac0b6f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 4200 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4200)

## ld · `::ld_nc_L1_evict_last_L2_cache_hint`

<a id="gate-8c565750a8dd09da"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 4761 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4761)

<a id="gate-df1533f2f4532277"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 4563 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4563)

<a id="gate-fe7955ed7e938237"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 4833 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4833)

<a id="gate-0a42d5aa1d608ef0"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 4629 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4629)

<a id="gate-3fc403ffe5521869"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 4695 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4695)

<a id="gate-46938abdf0b17242"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 4497 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4497)

## ld · `::ld_nc_L1_evict_last_L2_cache_hint_L2_256B`

<a id="gate-4a7f2a8655eccc61"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 4797 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4797)

<a id="gate-c68c2286e6d8172c"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 4596 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4596)

<a id="gate-f1bb850c86988f80"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 4662 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4662)

<a id="gate-5409be5a3a8d9506"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 4728 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4728)

<a id="gate-edbda402b682dc76"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 4530 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4530)

## ld · `::ld_nc_L1_no_allocate`

<a id="gate-3aff72d2ea76f1cf"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 5088 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5088)

<a id="gate-67e8b8be9befa6b2"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 4920 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4920)

<a id="gate-8b178f26217318ec"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 5156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5156)

<a id="gate-c440f4655e7faf32"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 4976 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4976)

<a id="gate-223447ad4d1e1150"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 5032 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5032)

<a id="gate-82b37a4a68ddfc72"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 4864 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4864)

## ld · `::ld_nc_L1_no_allocate_L2_256B`

<a id="gate-12525f1848005044"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 5122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5122)

<a id="gate-fb49d73f984a7f5f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 4948 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4948)

<a id="gate-ec1e760df57e85a5"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 5004 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5004)

<a id="gate-ec69b27554c7b63a"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 5060 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5060)

<a id="gate-7e45b1d596367dc4"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 4892 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L4892)

## ld · `::ld_nc_L1_no_allocate_L2_cache_hint`

<a id="gate-97ccfa81fc5a47e9"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 5453 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5453)

<a id="gate-0d28874c79f797a2"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 5255 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5255)

<a id="gate-060a3f4ce7ac08ad"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 5525 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5525)

<a id="gate-594e7b293f699e02"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 5321 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5321)

<a id="gate-289d2fdf6e4c8c4c"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 5387 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5387)

<a id="gate-37c16db719275bf3"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 5189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5189)

## ld · `::ld_nc_L1_no_allocate_L2_cache_hint_L2_256B`

<a id="gate-90153635e86265c1"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 5489 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5489)

<a id="gate-eaff1a83a5209190"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 5288 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5288)

<a id="gate-c8d8bbafd06168ff"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 5354 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5354)

<a id="gate-8aa64d7dc116bf3f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 5420 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5420)

<a id="gate-7e19206de7171d76"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 5222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L5222)

## ld · `::ld_nc_L2_256B`

<a id="gate-c0fbc955e8a35a9d"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 3046 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3046)

<a id="gate-1becf73417f3434b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 2872 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2872)

<a id="gate-7e7a3155ae3f64be"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 2928 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2928)

<a id="gate-1801530d1411f76b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2984 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2984)

<a id="gate-51a7528a9c3329af"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 2816 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2816)

## ld · `::ld_nc_L2_cache_hint`

<a id="gate-80dddd1bb08232f3"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 3377 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3377)

<a id="gate-332f564d3796cf86"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 3179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3179)

<a id="gate-aee2388b9200fb4b"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 3449 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3449)

<a id="gate-f7ce97655e1161b5"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 3245 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3245)

<a id="gate-24f622439163f9bc"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 3311 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3311)

<a id="gate-dca9426be526a0d2"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 3113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3113)

## ld · `::ld_nc_L2_cache_hint_L2_256B`

<a id="gate-c529d20e1796346c"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 3413 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3413)

<a id="gate-c329fb4f22c23057"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 3212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3212)

<a id="gate-323deecef7c5042f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 3278 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3278)

<a id="gate-a4f46c26a9611579"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 3344 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3344)

<a id="gate-934f562722a75c9b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 3146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L3146)

## mbarrier_arrive · `::::cuda::std::uint64_t mbarrier_arrive`

<a id="gate-2953ddc888c1d14c"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L82)

<a id="gate-bb88f01669f93bea"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L133)

<a id="gate-ca7838b8172757a4"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 255 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L255)

<a id="gate-4c3870cbefbbc172"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 304 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h#L304)

## mbarrier_arrive_expect_tx · `::::cuda::std::uint64_t mbarrier_arrive_expect_tx`

<a id="gate-191fe70343dedee9"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h#L30)

<a id="gate-30f7c63cd5fc4882"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h#L119)

## mbarrier_expect_tx · `::mbarrier_expect_tx`

<a id="gate-29a8e764e9445814"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_expect_tx.h#L30)

<a id="gate-a4670388de1be125"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_expect_tx.h#L78)

[返回PORTABLE ptx 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
