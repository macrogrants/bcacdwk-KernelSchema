# SM100 mma · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits`

<a id="gate-1898774cd08d45f8"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 2801 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2801)

<a id="gate-23a1f61e35990a99"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 3058 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3058)

<a id="gate-08758ef4381cef99"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 3196 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3196)

<a id="gate-dd3d4c6e73812b4a"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 3374 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3374)

<a id="gate-f151f6da67f49449"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 2640 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2640)

<a id="gate-d903c1d88b660f11"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 2801 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2801)

<a id="gate-9330dc99860ad060"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 3058 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3058)

<a id="gate-84a64b96c2760f6c"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 3196 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3196)

<a id="gate-4c764d05bc2ce87a"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 3374 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3374)

<a id="gate-c4a59feccff36033"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@e8ecfad7 第 4274 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4274)

<a id="gate-db6c09b0c8d84aed"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@e8ecfad7 第 4465 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4465)

<a id="gate-0304293f2df3db7d"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [hpc-ops@383b07ad 第 4272 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4272)

<a id="gate-ba32a49eb395626a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [hpc-ops@383b07ad 第 4463 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4463)

<a id="gate-f9e5a095c282ae93"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@147f5673 第 3567 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3567)

<a id="gate-c3ea13a4e4156ab1"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@147f5673 第 3758 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3758)

<a id="gate-fb43a346dd268ea0"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@71275920 第 3567 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3567)

<a id="gate-4d49c963a213fddc"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@71275920 第 3758 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3758)

<a id="gate-72fc05d12cb94d26"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 2490 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2490)

<a id="gate-8bee08113b94fb46"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 2751 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2751)

<a id="gate-63eea3fb7465e785"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 2486 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2486)

<a id="gate-0a858ec82145f974"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 2747 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2747)

<a id="gate-75947284f9c5390c"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1954 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1954)

<a id="gate-76b1d25e19f0a6b3"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 2118 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2118)

<a id="gate-d931e0768fa783a3"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1954 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1954)

<a id="gate-32a4dcc60c83a0c7"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 2118 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2118)

<a id="gate-1c507a3adf996f9b"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 2663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2663)

<a id="gate-2c00b1751c96f0a0"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 2659 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2659)

<a id="gate-51345bcf3c8df793"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@147f5673 第 2030 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2030)

<a id="gate-209972bb2a070609"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@71275920 第 2030 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2030)

<a id="gate-95db891ed35461dc"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [cutlass@e8ecfad7 第 1378 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1378)

<a id="gate-120af77e29bf2851"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [cutlass@e8ecfad7 第 1632 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1632)

<a id="gate-06a4f7d39fcda0be"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [cutlass@e8ecfad7 第 2317 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2317)

<a id="gate-e5907d7445103081"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [cutlass@e8ecfad7 第 2569 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2569)

<a id="gate-729754178686b372"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [hpc-ops@383b07ad 第 1374 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1374)

<a id="gate-6bb83f9d80f0ac94"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [hpc-ops@383b07ad 第 1628 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1628)

<a id="gate-40ad203d97eba173"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [hpc-ops@383b07ad 第 2313 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2313)

<a id="gate-b5dfdd996c7c538c"></a> `sizeof_bits_v<ab_vtype>` 必须等于 `16`。 [hpc-ops@383b07ad 第 2565 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2565)

<a id="gate-65ecc9323be5c1c2"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1337)

<a id="gate-64e9b7dc49bf0230"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1769 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1769)

<a id="gate-968287969b31c29f"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1857 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1857)

<a id="gate-47ce32ebb5185e23"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2276 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2276)

<a id="gate-10fbcf4049818e7b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2705 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2705)

<a id="gate-f4f864c9d493fc62"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2793 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2793)

<a id="gate-b12f840d72e2ff77"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3304 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3304)

<a id="gate-89f1c65568fda1b0"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3721 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3721)

<a id="gate-61d3bab1429819b0"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3945 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3945)

<a id="gate-18cd21434302b95e"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4040 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4040)

<a id="gate-30e5913855f9176c"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4422 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4422)

<a id="gate-fda615e798605b09"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1333 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1333)

<a id="gate-58b5e29554a3dc73"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1765 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1765)

<a id="gate-487cdea1da859f3e"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1853 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1853)

<a id="gate-cf9b09572d29ac0a"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2272 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2272)

<a id="gate-5fc40a15665f4990"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2701 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2701)

<a id="gate-9f0df2ea94794d12"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2789 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2789)

<a id="gate-45478d29c215d039"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3300 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3300)

<a id="gate-bf4ec023eb81a1aa"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3718 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3718)

<a id="gate-042b1f26354a56df"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3943 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3943)

<a id="gate-0cf439c83fcb3c25"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4038 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4038)

<a id="gate-8717300f443e20e0"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4420 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4420)

<a id="gate-5709c9a449aefa42"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1333 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1333)

<a id="gate-dabbfdd52441c857"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1488 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1488)

<a id="gate-daa4003a702c9109"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1576 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1576)

<a id="gate-29b28de21cb1b822"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1919 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1919)

<a id="gate-32cf29ca856ff553"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2072 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2072)

<a id="gate-f7e902fa9a1250d3"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2160 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2160)

<a id="gate-a6336f4cda37f2ec"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2595 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2595)

<a id="gate-381422f85bcb9d72"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3013 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3013)

<a id="gate-2466a248532c0e06"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3238 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3238)

<a id="gate-9d183851bd0523fb"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3333 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3333)

<a id="gate-2949fca9f5c1574c"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3715 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3715)

<a id="gate-baef8713d68d56e5"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1333 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1333)

<a id="gate-8130b11a520632cf"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1488 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1488)

<a id="gate-3496969f70602826"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1576 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1576)

<a id="gate-56e0a38d465c3b41"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1919 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1919)

<a id="gate-62cf7a07a1c4e44a"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2072 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2072)

<a id="gate-d92e97899cae8074"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2160)

<a id="gate-4ba5e6160deff645"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2595 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2595)

<a id="gate-fb399043eb179e04"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3013 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3013)

<a id="gate-9e975db2d658c68b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3238 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3238)

<a id="gate-bee617bc82ff29e6"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3333 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3333)

<a id="gate-a3c30caaeaa6dbbb"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3715 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3715)

<a id="gate-7f626bd3e118e9b3"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1338)

<a id="gate-b8566581091e17c9"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1510 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1510)

<a id="gate-c474eb1923d07029"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1593 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1593)

<a id="gate-fc6c894e39f539d2"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1770 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1770)

<a id="gate-0c4ca6f65b16ea30"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1858 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1858)

<a id="gate-0140474fe0fc869a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1950 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1950)

<a id="gate-a9dd983c42073f8d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2277 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2277)

<a id="gate-a6fa8059fdfd03ad"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2446)

<a id="gate-5673c9eac6f35f48"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2529 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2529)

<a id="gate-ff53b17a76d5c897"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2706 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2706)

<a id="gate-dcfeeca928fcfa8a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2794 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2794)

<a id="gate-092088af0596fb7a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2886 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2886)

<a id="gate-e019a22535f7c4e1"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3305)

<a id="gate-4d0d6155410d4904"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3722 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3722)

<a id="gate-e3b7871d6bc00633"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3946 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3946)

<a id="gate-15eda3a10322a1ee"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4041 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4041)

<a id="gate-06d604ebc7e5fddc"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4423 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4423)

<a id="gate-5ff819dbb66d62be"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1334 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1334)

<a id="gate-df1461bf0d8130c2"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1506 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1506)

<a id="gate-3c02b8897147b6be"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1589 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1589)

<a id="gate-aa4d9dba50e6f9be"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1766 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1766)

<a id="gate-263a8fddda8568dd"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1854 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1854)

<a id="gate-8641fa2cfcfe8a82"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1946 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1946)

<a id="gate-1ac8e870fb5500d3"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2273 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2273)

<a id="gate-53a9f4aa592aed6f"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2442 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2442)

<a id="gate-4f558111d0496bbf"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2525 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2525)

<a id="gate-2ca0e57b981ae663"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2702 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2702)

<a id="gate-d7ebea320b6ce271"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2790 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2790)

<a id="gate-da8f54ca716498b6"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2882 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2882)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
