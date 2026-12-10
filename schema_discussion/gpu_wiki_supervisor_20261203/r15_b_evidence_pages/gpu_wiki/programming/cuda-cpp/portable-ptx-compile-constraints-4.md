# PORTABLE ptx · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## prmt · `::::cuda::std::uint32_t prmt`

<a id="gate-83ee457e6261807b"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L19)

<a id="gate-31d9f39e48fced24"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L20)

## prmt · `::::cuda::std::uint32_t prmt_b4e`

<a id="gate-9b78b2b1c077031e"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L83)

<a id="gate-c05d785f8f05925d"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L84)

## prmt · `::::cuda::std::uint32_t prmt_ecl`

<a id="gate-ce16c4a461e73b6e"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L147)

<a id="gate-58628bcb90936ea3"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L148)

## prmt · `::::cuda::std::uint32_t prmt_ecr`

<a id="gate-7f5394cf754a9504"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L179)

<a id="gate-e9e0a30ad998a28e"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L180)

## prmt · `::::cuda::std::uint32_t prmt_f4e`

<a id="gate-cca1b015caa2d716"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L51)

<a id="gate-aa643dacf8b03793"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L52)

## prmt · `::::cuda::std::uint32_t prmt_rc16`

<a id="gate-5f532cf9b9852f7d"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L211)

<a id="gate-27dcb3e7d2650f29"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L212)

## prmt · `::::cuda::std::uint32_t prmt_rc8`

<a id="gate-9f4cd5404d77fee8"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L115)

<a id="gate-930772c11d2a9531"></a> 当 `编译分支 __cccl_ptx_isa >= 200` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h#L116)

## red_async · `::red_async`

<a id="gate-5b1ff60d22991474"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 306 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L306)

<a id="gate-99fd36604b8bab46"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 341 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L341)

<a id="gate-2ab20f15b6a3ecec"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 376 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h#L376)

## shl · `::shl`

<a id="gate-209468a32d83c046"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shl.h#L18)

<a id="gate-9063543481b1b3da"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shl.h#L19)

<a id="gate-d92f9a5f1e56ac52"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shl.h#L48)

<a id="gate-1ca7849f31e1bd4f"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shl.h#L49)

<a id="gate-2b4aa10211335204"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shl.h#L78)

<a id="gate-597f661d97a544d0"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shl.h#L79)

## shr · `::shr`

<a id="gate-f70ea6b87257f14d"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shr.h#L18)

<a id="gate-80160568502df00b"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shr.h#L19)

<a id="gate-535cc773daad6342"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shr.h#L48)

<a id="gate-74cbb8a53affc607"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shr.h#L49)

<a id="gate-bc9f6f58ea6030df"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shr.h#L78)

<a id="gate-7ac8bcf4542cd5c8"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/shr.h#L79)

## st · `::st`

<a id="gate-5135c2e90f444833"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L130)

<a id="gate-110da01f05766a26"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L46)

<a id="gate-82fd80a0b5cabeed"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 163 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L163)

<a id="gate-6f12b29b1534b870"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L74)

<a id="gate-0a3485c6a16d15e8"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L102)

<a id="gate-782f97da883c00a9"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L21)

## st · `::st_L1_evict_first`

<a id="gate-caaaf9bbb2305bb2"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 501 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L501)

<a id="gate-5d008bc30ad4079f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 417 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L417)

<a id="gate-8b83eab82e718983"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 534 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L534)

<a id="gate-826e25a4d93319b2"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 445 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L445)

<a id="gate-d7eac7fcadd87d54"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 473 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L473)

<a id="gate-ea05fa789f73f81d"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 392 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L392)

## st · `::st_L1_evict_first_L2_cache_hint`

<a id="gate-06a37cd837e39fa3"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 694 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L694)

<a id="gate-3a4075b352e1d116"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 598 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L598)

<a id="gate-75f5118f1c139b7e"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 730 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L730)

<a id="gate-1fc03a381327c9b5"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 630 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L630)

<a id="gate-b874db2e1229eb38"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 662 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L662)

<a id="gate-d3b4b94fbc29ec86"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 568 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L568)

## st · `::st_L1_evict_last`

<a id="gate-2685667e5e5a9156"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 872 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L872)

<a id="gate-e583405599ec887c"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 788 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L788)

<a id="gate-6695ac0339918db6"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 905 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L905)

<a id="gate-e4d677d7158be516"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 816 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L816)

<a id="gate-53b025bacf1940bc"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 844 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L844)

<a id="gate-31732dd3855d72f7"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 763 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L763)

## st · `::st_L1_evict_last_L2_cache_hint`

<a id="gate-61d97c16877a91e3"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1065 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1065)

<a id="gate-7fd3e646b8d3f015"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 969 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L969)

<a id="gate-6ae0e1beae31fbf2"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 1101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1101)

<a id="gate-04499ddb59e6dcd5"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1001 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1001)

<a id="gate-d26d85f225f967ad"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1033 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1033)

<a id="gate-2d7e1ede894c668b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 939 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L939)

## st · `::st_L1_no_allocate`

<a id="gate-adb03ca91ce642b2"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1243)

<a id="gate-ff26b6bff630dd03"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1159)

<a id="gate-54a0889fb7979e6f"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 1276 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1276)

<a id="gate-59bb1d014dabe15c"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1187)

<a id="gate-c1808b1070013c07"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1215 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1215)

<a id="gate-8e2b1ede8a6fdbdd"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1134)

## st · `::st_L1_no_allocate_L2_cache_hint`

<a id="gate-b028f3904b451d6f"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1436 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1436)

<a id="gate-cae902323a10c905"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1340 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1340)

<a id="gate-df06ed05ff09d7b8"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 1472 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1472)

<a id="gate-b0246545602d504f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1372)

<a id="gate-5896f9ece0322124"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1404 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1404)

<a id="gate-bbfad1a9747e3156"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1310 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L1310)

## st · `::st_L2_cache_hint`

<a id="gate-128835a0a19f9544"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 323 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L323)

<a id="gate-3bd4a0d8dc312ba2"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L227)

<a id="gate-bc85f2b702b30bbd"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 359 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L359)

<a id="gate-92d3cb315a18eac1"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L259)

<a id="gate-1f03b4633c05ec0e"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 291 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L291)

<a id="gate-0fb6edc2084e0652"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L197)

## st_async · `::st_async`

<a id="gate-2ea19e9efaaade2a"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st_async.h#L105)

<a id="gate-1607e6b9bf6c645b"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`_Type 的字节数` 必须等于 `4`）；（`_Type 的字节数` 必须等于 `8`）。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st_async.h#L21)

<a id="gate-de1bec792ed6f246"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`_Type 的字节数` 必须等于 `4`）；（`_Type 的字节数` 必须等于 `8`）。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st_async.h#L63)

## tcgen05_alloc · `::tcgen05_alloc`

<a id="gate-b1f29f8bf1e341d9"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_alloc.h#L23)

## tcgen05_alloc · `::tcgen05_dealloc`

<a id="gate-cb1806974bac573a"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_alloc.h#L66)

## tcgen05_alloc · `::tcgen05_relinquish_alloc_permit`

<a id="gate-06ab9036492d4846"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_alloc.h#L100)

## tcgen05_commit · `::tcgen05_commit`

<a id="gate-d17bc9c3a7d92683"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_commit.h#L22)

## tcgen05_commit · `::tcgen05_commit_multicast`

<a id="gate-81d69be85dc24cfe"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_commit.h#L65)

## tcgen05_cp · `::tcgen05_cp_128x128b`

<a id="gate-f8366bcba3219003"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L94)

## tcgen05_cp · `::tcgen05_cp_128x128b_b8x16_b4x16_p64`

<a id="gate-009f65775c18e1c0"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 550 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L550)

## tcgen05_cp · `::tcgen05_cp_128x128b_b8x16_b6x16_p32`

<a id="gate-56f066200617e617"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 316 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L316)

## tcgen05_cp · `::tcgen05_cp_128x256b`

<a id="gate-ec2fa8540e89e142"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L22)

## tcgen05_cp · `::tcgen05_cp_128x256b_b8x16_b4x16_p64`

<a id="gate-b0a41ce6f657a5b5"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 476 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L476)

## tcgen05_cp · `::tcgen05_cp_128x256b_b8x16_b6x16_p32`

<a id="gate-f67ae5418e6d343c"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 242 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L242)

## tcgen05_cp · `::tcgen05_cp_32x128b_warpx4`

<a id="gate-fdca249def92e2e8"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L205)

## tcgen05_cp · `::tcgen05_cp_32x128b_warpx4_b8x16_b4x16_p64`

<a id="gate-d791f518f8ecaa55"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 673 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L673)

## tcgen05_cp · `::tcgen05_cp_32x128b_warpx4_b8x16_b6x16_p32`

<a id="gate-472b7302a4f37cec"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 439 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L439)

## tcgen05_cp · `::tcgen05_cp_4x256b`

<a id="gate-1b7829aa3dfe7a11"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L58)

## tcgen05_cp · `::tcgen05_cp_4x256b_b8x16_b4x16_p64`

<a id="gate-25d8ef4d5eeabe8b"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 513 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L513)

## tcgen05_cp · `::tcgen05_cp_4x256b_b8x16_b6x16_p32`

<a id="gate-617bedfdfce63c4e"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 279 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L279)

## tcgen05_cp · `::tcgen05_cp_64x128b_warpx2_01_23`

<a id="gate-a422add28da02c44"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 168 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L168)

## tcgen05_cp · `::tcgen05_cp_64x128b_warpx2_01_23_b8x16_b4x16_p64`

<a id="gate-ebad84e20c46f7b6"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 630 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L630)

## tcgen05_cp · `::tcgen05_cp_64x128b_warpx2_01_23_b8x16_b6x16_p32`

<a id="gate-91e9eeaec7ef03c8"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 396 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L396)

## tcgen05_cp · `::tcgen05_cp_64x128b_warpx2_02_13`

<a id="gate-dd651a3ba1aaa787"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L131)

## tcgen05_cp · `::tcgen05_cp_64x128b_warpx2_02_13_b8x16_b4x16_p64`

<a id="gate-e1bdf829048546ac"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 587 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L587)

## tcgen05_cp · `::tcgen05_cp_64x128b_warpx2_02_13_b8x16_b6x16_p32`

<a id="gate-cdd8722cd11d5584"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L353)

## tcgen05_ld · `::::cuda::std::int32_t tcgen05_ld_red_16x32bx2`

<a id="gate-3b7fc680977bb792"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）。 [cccl@87686768 第 8039 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8039)

<a id="gate-417258acb8432e9a"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）。 [cccl@87686768 第 8235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8235)

<a id="gate-5e3a3b740ac9e3b0"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）。 [cccl@87686768 第 8447 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8447)

<a id="gate-9f4f356b308d761a"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）。 [cccl@87686768 第 8725 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8725)

<a id="gate-8868ddd0bd802fb0"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）。 [cccl@87686768 第 9091 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9091)

<a id="gate-e7049034f8378596"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）。 [cccl@87686768 第 9627 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L9627)

<a id="gate-d32a3e19bb7f0786"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）。 [cccl@87686768 第 10501 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10501)

[返回PORTABLE ptx 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
