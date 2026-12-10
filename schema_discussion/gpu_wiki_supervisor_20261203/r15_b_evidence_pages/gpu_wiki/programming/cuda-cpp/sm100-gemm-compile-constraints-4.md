# SM100 gemm · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `::mma_unpack`

<a id="gate-3acd3c8f5823d825"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2857 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2857)

<a id="gate-4e5fc83b1bd28505"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3102)

<a id="gate-932af26bcaea2f94"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3430 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3430)

<a id="gate-7e4f3623c42a7933"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3623 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3623)

<a id="gate-39bf595811613b2e"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3818 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3818)

<a id="gate-3ff9c1373619cb58"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3904 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3904)

<a id="gate-2d87d1bc3b627afc"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2123 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2123)

<a id="gate-e31233556dfb7d5b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2350 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2350)

<a id="gate-c105de4f295cba4f"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 2853 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2853)

<a id="gate-a11c98c86f1c83dc"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2685 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2685)

<a id="gate-472e59831a10c7fc"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2858 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2858)

<a id="gate-53f368d2f946b033"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3103)

<a id="gate-2f2409e131d7822b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3431 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3431)

<a id="gate-a65f4f50c08459f8"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3624 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3624)

<a id="gate-7aac8be9e511f7dd"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3819 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3819)

<a id="gate-46b311bc58e88509"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3905 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3905)

<a id="gate-ce80c588c9a20b4e"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2124 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2124)

<a id="gate-159a8cd7b41a3f88"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2351 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2351)

<a id="gate-76b14d79eaea8f93"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2682 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2682)

<a id="gate-21f3c10b251be0e1"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2855 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2855)

<a id="gate-063fb6a85daa3c3a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3100)

<a id="gate-f952e5f41812641a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3428 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3428)

<a id="gate-33e3fcc6ae08081e"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3621 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3621)

<a id="gate-b725e8a2faef9106"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3816 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3816)

<a id="gate-a4c4e33d9fb58ab2"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3902 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3902)

<a id="gate-b089144ff6c5757c"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2121 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2121)

<a id="gate-0c37453501cc5998"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2348 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2348)

## mma_traits_sm100 · `MMA_Traits`

<a id="gate-f12238b3c1d74973"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@f3fde583 第 3060 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3060)

<a id="gate-9110d24183da9bd0"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@f3fde583 第 2642 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2642)

<a id="gate-f001a4b4816b4452"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 2081 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2081)

<a id="gate-358d8a7acfe2f114"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 2311 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2311)

<a id="gate-a8d68be09c84a234"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 3059 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3059)

<a id="gate-339c32600206bc89"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 2310 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2310)

<a id="gate-da7574723d7840f2"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 2641 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2641)

<a id="gate-1a0722a7d26e45e8"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 2080 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2080)

<a id="gate-d6bb73afafd130e6"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 4001 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L4001)

<a id="gate-a69d08805d3f391b"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 2640 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2640)

<a id="gate-6107a6bdfc64f118"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 2801 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2801)

<a id="gate-af8ca4f579c336e7"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 3058 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3058)

<a id="gate-cbf6cf1f1dba4b56"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 3196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3196)

<a id="gate-43f09cf4fd204b15"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 3374 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3374)

<a id="gate-c46361ed0fc2aa44"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@df18f5e4 第 2079 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2079)

<a id="gate-e5125e1960505bed"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@df18f5e4 第 2309 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2309)

<a id="gate-c07633f5837370df"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@f3fde583 第 3567 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3567)

<a id="gate-c5c4199780277068"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@f3fde583 第 3758 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3758)

<a id="gate-fedf7c22e367ae6a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1954 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1954)

<a id="gate-9b4e9f682ea1a6da"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 2118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2118)

<a id="gate-63e6dff57c76d7b7"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1745 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1745)

<a id="gate-7ca872d20bafdee4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@f3fde583 第 2030 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2030)

<a id="gate-7d4e0687c1647928"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1333 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1333)

<a id="gate-20e41c77cce17ee0"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1488 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1488)

<a id="gate-56597aff7aaf52e3"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1576 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1576)

<a id="gate-49f31bd7c66dcda7"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1919 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1919)

<a id="gate-4acb7a5520761a85"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2072 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2072)

<a id="gate-dc8a1233e6737801"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2160)

<a id="gate-acbe93e3d317e307"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2595 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2595)

<a id="gate-8d8ad916e07c827a"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3013 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3013)

<a id="gate-0b1f1a2cd2b56dce"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3238 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3238)

<a id="gate-9e4737de8e2273a0"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3333 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3333)

<a id="gate-0af6aea90b44274e"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3715 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3715)

<a id="gate-ae2eaf54b4b39852"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1300 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1300)

<a id="gate-95249fa0c6b626d9"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1710 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1710)

<a id="gate-b8aefcd385a4dd4b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2495 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2495)

<a id="gate-ac6a2092724a66dc"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2678 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2678)

<a id="gate-5c7d0c21a5b3b5ab"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1334 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1334)

<a id="gate-2d75820ebbe295bf"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1409 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1409)

<a id="gate-3fd7a9ef33b8b7d8"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1489 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1489)

<a id="gate-1346d41113277c72"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1577 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1577)

<a id="gate-e2d17e4b7d6c7afe"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1920 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1920)

<a id="gate-73f45239bf2d3f6c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1993 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1993)

<a id="gate-1d102e75a7a02e4a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2073 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2073)

<a id="gate-a1e596e41ee44592"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2161)

<a id="gate-ff1085db29d656be"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2596 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2596)

<a id="gate-3ff25686278d54ac"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3014 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3014)

<a id="gate-19207373d30bcfbd"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3239)

<a id="gate-5fce5e7f77ccd43f"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3334 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3334)

<a id="gate-19511c82ad6042ae"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3716 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3716)

<a id="gate-823ebba1c464dc45"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1301 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1301)

<a id="gate-807b8f2f0df400c3"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1376 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1376)

<a id="gate-7ff3ae2857154400"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1711 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1711)

<a id="gate-48983a3be0347620"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1784 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1784)

<a id="gate-2f4f69d66716f1c9"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2496 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2496)

<a id="gate-755e49e12ad73e15"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2679 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2679)

<a id="gate-3881d1331d82c419"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 1485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1485)

<a id="gate-b4bd3d36be3035a0"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 1573 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1573)

<a id="gate-896d8a65c42a0b62"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 2069 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2069)

<a id="gate-e2593de8fb354faf"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 2157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2157)

<a id="gate-b96328f4f20dc705"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 2592 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2592)

<a id="gate-c20fd9fa3fa1874b"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 3010 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3010)

<a id="gate-a88cdd03e9ef1c86"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 3235 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3235)

<a id="gate-25bcf8ed9f039b7f"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1408 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1408)

<a id="gate-44028b9d50d9a46d"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1992 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1992)

<a id="gate-865137a3fae4cf5e"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1375 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1375)

<a id="gate-b293cfb5c862cf74"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1783 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1783)

<a id="gate-71d59109c05ae829"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1335)

<a id="gate-9300af52dd61dec0"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1410)

<a id="gate-4dc159c6fc4abed9"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1490 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1490)

<a id="gate-bb8aa707f6ae3f6e"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1578 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1578)

<a id="gate-81b2d9e3eba71cad"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1921 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1921)

<a id="gate-a30ddc03c338cc5c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1994 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1994)

<a id="gate-21d0d6c105190e73"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2074 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2074)

<a id="gate-9935411121924545"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2162)

<a id="gate-92a575fd6192a19a"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2597 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2597)

<a id="gate-ba0ae223bbc90b29"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3015 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3015)

<a id="gate-3f7872785438e6c9"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3240)

<a id="gate-d80e9ebc264f478d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3335)

<a id="gate-82d7f18985f73d2d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3717 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3717)

<a id="gate-e1120528c8cce05b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1302 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1302)

<a id="gate-1d0e1ab19b1ff6b8"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1377 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1377)

<a id="gate-dfd34562385b39c2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1712 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1712)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
