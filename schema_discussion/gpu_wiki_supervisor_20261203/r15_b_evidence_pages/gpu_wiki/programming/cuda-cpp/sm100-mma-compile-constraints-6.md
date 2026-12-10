# SM100 mma · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `::mma_unpack`

<a id="gate-2cc7a75dfed2ad44"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3818 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3818)

<a id="gate-17ba131dbd25088a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3904 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3904)

<a id="gate-8701b8fe61c911a5"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2684 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2684)

<a id="gate-1573e7a2184c93fe"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2857 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2857)

<a id="gate-42e4dd34e5c3d0ac"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3102)

<a id="gate-d1578fcde432e7a7"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3430 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3430)

<a id="gate-5c40460cbf9aa2c3"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3623 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3623)

<a id="gate-283ad515d1541547"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3818 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3818)

<a id="gate-0cc228610ff530d8"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3904 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3904)

<a id="gate-ca2acfdd7c9db864"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3561 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3561)

<a id="gate-0fb2601982431633"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 3558 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3558)

<a id="gate-0bd4cb515c6baf34"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 2853 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2853)

<a id="gate-24804647c70ac2ad"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 2853 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2853)

<a id="gate-88f29451011e6746"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1679 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1679)

<a id="gate-5ff56a4908478966"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2615 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2615)

<a id="gate-d2255e778fc1de18"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1675 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1675)

<a id="gate-9e5d6cde24dbb33f"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2611 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2611)

<a id="gate-5233a05870fbadbd"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1427 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1427)

<a id="gate-c1378cae2b180cbe"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1681)

<a id="gate-9d28856ce2bcde80"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2365)

<a id="gate-401e652520b4c39f"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2617 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2617)

<a id="gate-2b1ca856c006a7a6"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3566 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3566)

<a id="gate-78f83a51c4ce9e65"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4138)

<a id="gate-1f3218ea58308c36"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4331 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4331)

<a id="gate-60d69fdcca2dbc7f"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4526 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4526)

<a id="gate-cd03fb67f4e7b7b2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4612 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4612)

<a id="gate-14aa77bd54c927fc"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1423 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1423)

<a id="gate-d2178dc4cb1f6631"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1677 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1677)

<a id="gate-f5b2fc0ec49126ae"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2361 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2361)

<a id="gate-51587c666ad45043"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2613 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2613)

<a id="gate-8cba34ee8b906769"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3390 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3390)

<a id="gate-b9082ca159ddada3"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3563 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3563)

<a id="gate-8432ba30d653fc5c"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3808 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3808)

<a id="gate-e4d0bedfaa965c9d"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4136 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4136)

<a id="gate-5e9fbcbe99001518"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4329 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4329)

<a id="gate-2d8f99a772400bff"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4524 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4524)

<a id="gate-47cd7238a4ba90fc"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4610 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4610)

<a id="gate-b8bf86a10f0c10d3"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2685 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2685)

<a id="gate-e220315e0596dea6"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2858 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2858)

<a id="gate-e1bd8117de8da047"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3103 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3103)

<a id="gate-c2cd6efa49c453bf"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3431 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3431)

<a id="gate-d22a4797a76d6c8f"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3624 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3624)

<a id="gate-988f0a4be3b033e9"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3819 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3819)

<a id="gate-c5d0c5f2b10e20ab"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3905 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3905)

<a id="gate-269efcd8d53c08ce"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2685 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2685)

<a id="gate-9b0291e596b7f559"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2858 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2858)

<a id="gate-17e5b4773521486e"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3103)

<a id="gate-c100a10452810239"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3431 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3431)

<a id="gate-4feacc7a057a47aa"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3624 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3624)

<a id="gate-16f5f5e154302268"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3819 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3819)

<a id="gate-dd234d6cc47781e2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3905 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3905)

<a id="gate-981e95b2bfd3c6dd"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1424)

<a id="gate-d57b2cf2e55d6a3c"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1678 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1678)

<a id="gate-e649cee534bdcd73"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2362)

<a id="gate-f1b20e38f4e8f368"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2614 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2614)

<a id="gate-4f010bd0d8740c9d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3563 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3563)

<a id="gate-a8a268a5080ffa89"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4135)

<a id="gate-4901b64cb9034e9e"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4328)

<a id="gate-8b6133fbb86556bd"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4523 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4523)

<a id="gate-d2772fcf783bd623"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4609)

<a id="gate-bdae6ee09f09e3d5"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1420 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1420)

<a id="gate-38c66a783b8306bb"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1674 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1674)

<a id="gate-2c53c277f4736227"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2358 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2358)

<a id="gate-902f206626b76ba2"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2610 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2610)

<a id="gate-dfda102eab747d2a"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3387 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3387)

<a id="gate-0b929c2f64a4a546"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3560 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3560)

<a id="gate-0f8d957f1ccfb0ac"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3805 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3805)

<a id="gate-85560d8ab7f29bcb"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4133)

<a id="gate-d311685149e5ba78"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4326 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4326)

<a id="gate-b1ac7265253bb906"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4521 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4521)

<a id="gate-0d7ef87a1cb1d407"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4607 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4607)

<a id="gate-b0b41caf7d5938c2"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2682 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2682)

<a id="gate-5fa55a20b2dbd4bd"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2855 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2855)

<a id="gate-2b7de65f43648c41"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3100 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3100)

<a id="gate-393801720d276849"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3428 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3428)

<a id="gate-5c2a1761d41477f0"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3621 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3621)

<a id="gate-88035e038ed1e4e0"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3816 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3816)

<a id="gate-37c4fb0678631741"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3902 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3902)

<a id="gate-efdbf7158ffdecf6"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2682 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2682)

<a id="gate-25857b1ff49f7998"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2855 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2855)

<a id="gate-9261b23eb4bb2ee1"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3100)

<a id="gate-92a3438b0b815217"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3428 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3428)

<a id="gate-56c548e5aaa1412e"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3621 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3621)

<a id="gate-a7ce98711d91121e"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3816 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3816)

<a id="gate-22047bfe1494f20b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3902 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3902)

## mma_traits_sm100 · `MMA_Traits`

<a id="gate-a11e95bc3fb5611f"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）））。 [hpc-ops@383b07ad 第 3765 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3765)

<a id="gate-3989aa2729f46062"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@147f5673 第 3060 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3060)

<a id="gate-ecba09672530ed0f"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@71275920 第 3060 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3060)

<a id="gate-84288631b122e6cf"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））。 [hpc-ops@383b07ad 第 3347 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3347)

<a id="gate-ea6d636b6c57a4b6"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@147f5673 第 2642 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2642)

<a id="gate-8deddd43e09d30fa"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@71275920 第 2642 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2642)

<a id="gate-82b2b94807d1ea56"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 3764 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3764)

<a id="gate-5ec0916fd4f9304e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 3059 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3059)

<a id="gate-8380bcfbef6441cf"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 3059 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3059)

<a id="gate-546d3de0a8c69851"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 3346 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3346)

<a id="gate-9b186edf734a0259"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 2641 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2641)

<a id="gate-0303de42b487040a"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 2641 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2641)

<a id="gate-77fa97a5c8ebb514"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 4708 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4708)

<a id="gate-c52a941b6064361b"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [hpc-ops@383b07ad 第 4706 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4706)

<a id="gate-1f78f1af7aec3073"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@147f5673 第 4001 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L4001)

<a id="gate-23c87500623d2ab8"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@71275920 第 4001 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L4001)

<a id="gate-3e596f4bb319bf6e"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3509 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3509)

<a id="gate-9a88c2d5dce9789d"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3903 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3903)

<a id="gate-297d5e96cd47afde"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 4081 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4081)

<a id="gate-dedc2c9f01846988"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3345 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3345)

<a id="gate-d75c224038d6f457"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3506 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3506)

<a id="gate-145199b93172b741"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3763 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3763)

<a id="gate-653e7dad92a9fd77"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3901 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3901)

<a id="gate-a0558596fc80e158"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 4079 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4079)

<a id="gate-000c3c5ab652abb1"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 2640 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2640)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
