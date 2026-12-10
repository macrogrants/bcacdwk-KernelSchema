# SM90 mma · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90 · `::constexpr`

<a id="gate-e92717341a41eb98"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 998 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L998)

<a id="gate-0b3995c31112d0ed"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 2250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2250)

<a id="gate-696f0cd2c15d26b0"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 2335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2335)

<a id="gate-452020037e4bba98"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 2420 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2420)

<a id="gate-d6a81cdfd254ced7"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 2505 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2505)

<a id="gate-bfb2f9c21469fec1"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 5175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5175)

<a id="gate-9313399d36ddc512"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 5330 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5330)

<a id="gate-7b6fc9f54fb724bf"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 5485 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5485)

<a id="gate-a36b38a91c6ba9a5"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 6737 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6737)

<a id="gate-9c2ecdd3428449cd"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 6822 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6822)

<a id="gate-540ec8d2a0b624a4"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 6907 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6907)

<a id="gate-60bd2920b498e0e5"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 6992 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6992)

<a id="gate-68999506fb4d619d"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 688 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L688)

<a id="gate-ad4f162c3cd105db"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 843 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L843)

<a id="gate-434e45d14d9cc32a"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 998 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L998)

<a id="gate-749f1984cd58559c"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 2250 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2250)

<a id="gate-cdefc61721d2dee0"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 2335 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2335)

<a id="gate-71fe532e5b7d2b98"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 2420 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2420)

<a id="gate-e72cea6d0dea0532"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 2505 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2505)

<a id="gate-113edbcdd0447f34"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 5175 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5175)

<a id="gate-359780137d44449f"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 5330 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5330)

<a id="gate-4c6e5502850fac03"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 5485 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5485)

<a id="gate-4530af968a326d3e"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 6737 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6737)

<a id="gate-63cb3eb62b185ac9"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 6822 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6822)

<a id="gate-326e37d549b108aa"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 6907 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6907)

<a id="gate-cec3f5c9041cffb6"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 6992 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6992)

<a id="gate-7ee5082fe8a66fd9"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 2931 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2931)

<a id="gate-761c65d46a8190ac"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 3086 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3086)

<a id="gate-68c975f0e026ba99"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 3241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3241)

<a id="gate-43ffcef1ccb9d945"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 4493 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4493)

<a id="gate-b0d68b48203183e0"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 4578 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4578)

<a id="gate-d8282ba91473cc89"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 4663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4663)

<a id="gate-bdec9b2f683f76ad"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 4748 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4748)

<a id="gate-0d322d83ecf04c3d"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 7419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7419)

<a id="gate-dfaca320fd3b337d"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 7574 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7574)

<a id="gate-45172b45c8cbb546"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 7729 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7729)

<a id="gate-95d66f70daaf4852"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 8981 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L8981)

<a id="gate-2cd151a2e4a0ba04"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 9066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9066)

<a id="gate-4240964c2bb909f4"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 9151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9151)

<a id="gate-86e9053a8e1d2f1f"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 9236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9236)

<a id="gate-23f66c0ed6c1bec1"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 2931 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2931)

<a id="gate-35768f9981b3e8ce"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 3086 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3086)

<a id="gate-774e4258cab68030"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 3241 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3241)

<a id="gate-634ff125386d4309"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 4493 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4493)

<a id="gate-47cc604a312fc064"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 4578 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4578)

<a id="gate-85f2d198b2385f53"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 4663 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4663)

<a id="gate-ffbf9d54d05ec189"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 4748 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4748)

<a id="gate-949618c1388ad343"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 7419 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7419)

<a id="gate-64c144d352f4fa0c"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 7574 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7574)

<a id="gate-de507b9cc9d9df3e"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 7729 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7729)

<a id="gate-1f1e9a1fffe1b193"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 8981 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L8981)

<a id="gate-b31dd449a2abcd0e"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 9066 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9066)

<a id="gate-b281a1757a1bbdea"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 9151 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9151)

<a id="gate-a21d9617d83311b7"></a> `size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 9236 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9236)

## mma_sm90 · `::rs_op_selector`

<a id="gate-e10c50c116e69302"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4857 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4857)

<a id="gate-264442c2531e9007"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5018 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5018)

<a id="gate-ce42c2670528a2f4"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4857 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4857)

<a id="gate-9132966bafdcc42b"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5018 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5018)

<a id="gate-44681a615083363b"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5019 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5019)

<a id="gate-93b0a084ea0af51b"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5019 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5019)

<a id="gate-0ddf4810b5892a91"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 5012 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5012)

<a id="gate-672cd3e35a7ee8b0"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 5167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5167)

<a id="gate-c482ed93cf244f79"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 5012 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5012)

<a id="gate-2ba7ac510383f3f9"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 5167 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5167)

<a id="gate-4b9bbc3f1f6e55be"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 4854 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4854)

<a id="gate-e9de02240fdfa244"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 4854 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4854)

<a id="gate-1944299b33ccfd1e"></a> `rank(TileShape_MNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 4855 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4855)

<a id="gate-1d5c1e2ab92bc5f2"></a> `rank(TileShape_MNK{})` 必须等于 `3`。 [cutlass@71275920 第 4855 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4855)

<a id="gate-a795d644816e48c0"></a> `size<0>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 4856 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4856)

<a id="gate-12ae8ef958d099fa"></a> `size<0>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 4856 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4856)

<a id="gate-b915376fc7e5c496"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `16` 整除。 [cutlass@e8ecfad7 第 4865 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4865)

<a id="gate-c17eb2c8d9e1205f"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `16` 整除。 [cutlass@71275920 第 4865 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4865)

<a id="gate-134ae57be8a6db73"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 5020 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5020)

<a id="gate-18ad5012dbdde52f"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 5020 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5020)

## mma_sm90 · `::rs_op_selector_sparse`

<a id="gate-3ea1ff67b5434a67"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7101)

<a id="gate-5e4adf85bfff2339"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7262)

<a id="gate-1e2587d4b8d0e170"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7101)

<a id="gate-92ebcf29bfe18ceb"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7262 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7262)

<a id="gate-93e89b0d04e93ead"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7263)

<a id="gate-a4836e94d7d57091"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7263 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7263)

<a id="gate-90f0dac123a06da8"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 7256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7256)

<a id="gate-3c301c379d52c20d"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 7411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7411)

<a id="gate-0a3044c5d4ee132b"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 7256 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7256)

<a id="gate-6fd18011d856234e"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 7411 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7411)

<a id="gate-bf22090c72e7e9d3"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 7098 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7098)

<a id="gate-c5a806aabbcbca26"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 7098 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7098)

<a id="gate-1913bac2afdc3e8f"></a> `rank(TileShape_MNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 7099 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7099)

<a id="gate-56d1ab0bf3a2f069"></a> `rank(TileShape_MNK{})` 必须等于 `3`。 [cutlass@71275920 第 7099 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7099)

<a id="gate-eb073190137bdb24"></a> `size<0>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 7100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7100)

<a id="gate-4261f169384c0cc0"></a> `size<0>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 7100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7100)

<a id="gate-12ae42b1de61c14c"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 7109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7109)

<a id="gate-f2a8cd38ab63c7af"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@71275920 第 7109 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7109)

<a id="gate-978f7672ede5f42b"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 7264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7264)

<a id="gate-06b014cb96502281"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 7264 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7264)

## mma_sm90 · `::ss_op_selector`

<a id="gate-2d52e807dd1d29a4"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L531)

<a id="gate-e1cc9530ef54399a"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 531 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L531)

<a id="gate-c921f24776bedc05"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L532)

<a id="gate-9953b31b90348639"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 532 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L532)

<a id="gate-cbeff74177ece89c"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L525)

<a id="gate-8926dc4e751d9666"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 680 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L680)

<a id="gate-4779730cb8f5a3d5"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 525 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L525)

<a id="gate-2c2398b22993d96c"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 680 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L680)

<a id="gate-f3f2f82b3193de53"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L368)

<a id="gate-b76689ca494c2fda"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 368 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L368)

<a id="gate-aa94f0d1fe42b65a"></a> `rank(TileShape_MNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L369)

<a id="gate-7a87ad9af017aa66"></a> `rank(TileShape_MNK{})` 必须等于 `3`。 [cutlass@71275920 第 369 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L369)

<a id="gate-9f4787862423f12a"></a> `size<0>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@e8ecfad7 第 370 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L370)

<a id="gate-260d067106625001"></a> `size<0>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@71275920 第 370 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L370)

<a id="gate-3a2092005591f05b"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `16` 整除。 [cutlass@e8ecfad7 第 378 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L378)

<a id="gate-067d58871b333944"></a> 当 `条件分支 (is_same_v<ElementC, half_t>)，条件分支 (is_same_v<ElementA, half_t> && is_same_v<ElementB, half_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `16` 整除。 [cutlass@71275920 第 378 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L378)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
