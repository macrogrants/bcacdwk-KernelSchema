# SM90 mma · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90 · `TileShape_MNK`

<a id="gate-9a2334a3cb9c909a"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 7074 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7074)

<a id="gate-97c8842d67775320"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 7881 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7881)

<a id="gate-7c4c77902a43fc55"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 8970 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L8970)

<a id="gate-599cdfaa361c88c1"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 9318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9318)

<a id="gate-9312fbc68e3acda8"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 1150 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L1150)

<a id="gate-19dd022e7a61b6f4"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 2239 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2239)

<a id="gate-34c8156deb14baa9"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 2587 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2587)

<a id="gate-de845f289d5b0c9a"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 3393 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3393)

<a id="gate-4b780bb7ceec56bf"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 4482 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4482)

<a id="gate-0de2c4e0d523fba4"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 4830 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4830)

<a id="gate-6f4868d1c942a81a"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 5637 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5637)

<a id="gate-fa86487eebe5c866"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 6726 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6726)

<a id="gate-93ffb1de6a412bfa"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 7074 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7074)

<a id="gate-2d30ac802fd8837a"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 7881 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7881)

<a id="gate-a83703121c65a462"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 8970 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L8970)

<a id="gate-6699ac56b61a6274"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@71275920 第 9318 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9318)

<a id="gate-0c9a7e15f8f33b73"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 2593 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2593)

<a id="gate-3cc854ef1ed6dc89"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 4836 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4836)

<a id="gate-6ac1e2cc888c91cf"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 7080 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7080)

<a id="gate-0c0fddbb519bebee"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 9324 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9324)

<a id="gate-420d733f2b5608ab"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@71275920 第 2593 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2593)

<a id="gate-28d4f1f8c3aa2302"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@71275920 第 4836 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4836)

<a id="gate-b2b7a1f66f7c96a8"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@71275920 第 7080 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7080)

<a id="gate-c2c3f4d8026a46c4"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@71275920 第 9324 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9324)

## mma_sm90_gmma · `::warpgroup_wait`

<a id="gate-00bb2badb398e3fb"></a> 同时满足：（`N` 最小为 `0`）；（`N` 最大为 `7`）。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L64)

<a id="gate-93f2f2553bb8b681"></a> 同时满足：（`N` 最小为 `0`）；（`N` 最大为 `7`）。 [cutlass@71275920 第 64 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L64)

## mma_sm90_gmma · `MMA_64x128x16_F16F16F16_RS`

<a id="gate-814514794468749a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 704 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L704)

<a id="gate-291ced9516bcd9ea"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 704 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L704)

## mma_sm90_gmma · `MMA_64x128x16_F32BF16BF16_RS`

<a id="gate-88f70afdc44d303a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2896 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2896)

<a id="gate-f61ca98eaafb8cc8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2896 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L2896)

## mma_sm90_gmma · `MMA_64x128x16_F32F16F16_RS`

<a id="gate-3890235021d922a9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1720)

<a id="gate-be6217d340672958"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1720 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L1720)

## mma_sm90_gmma · `MMA_64x16x16_F16F16F16_RS`

<a id="gate-a5e8922a67e172a1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L281)

<a id="gate-8aab74c344d29feb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 281 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L281)

## mma_sm90_gmma · `MMA_64x16x16_F32BF16BF16_RS`

<a id="gate-4149a2b54cda27aa"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2391)

<a id="gate-e669f2e8c0ba363c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2391 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L2391)

## mma_sm90_gmma · `MMA_64x16x16_F32F16F16_RS`

<a id="gate-a90c2a0833e6e0e1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1215)

<a id="gate-47136b552366c53d"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1215 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L1215)

## mma_sm90_gmma · `MMA_64x192x16_F16F16F16_RS`

<a id="gate-b17c0c35d680b273"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 839 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L839)

<a id="gate-ae1fed790f13b38b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 839 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L839)

## mma_sm90_gmma · `MMA_64x192x16_F32BF16BF16_RS`

<a id="gate-2cc7818dc48245ad"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3081 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3081)

<a id="gate-94aa2be1736d422e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3081 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L3081)

## mma_sm90_gmma · `MMA_64x192x16_F32F16F16_RS`

<a id="gate-09bdee5703c122a8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1905 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1905)

<a id="gate-cb51256cc2a16506"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1905 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L1905)

## mma_sm90_gmma · `MMA_64x256x16_F16F16F16_RS`

<a id="gate-a12350147c798000"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 994 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L994)

<a id="gate-a6df3def706a790b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 994 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L994)

## mma_sm90_gmma · `MMA_64x256x16_F32BF16BF16_RS`

<a id="gate-088844ba47bcb7d5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3306)

<a id="gate-1c0ca4e666a663f5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3306 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L3306)

## mma_sm90_gmma · `MMA_64x256x16_F32F16F16_RS`

<a id="gate-a9fbfca8016d0c6c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2130)

<a id="gate-a4801c895a916335"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L2130)

## mma_sm90_gmma · `MMA_64x32x16_F16F16F16_RS`

<a id="gate-6cb0346c456e9be1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L374)

<a id="gate-9c63d02f46501d55"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 374 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L374)

## mma_sm90_gmma · `MMA_64x32x16_F32BF16BF16_RS`

<a id="gate-a380fb04777ad74a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2491)

<a id="gate-70ec435371b4b357"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2491 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L2491)

## mma_sm90_gmma · `MMA_64x32x16_F32F16F16_RS`

<a id="gate-e302603f9d358006"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1315)

<a id="gate-9f5fb59609e042c0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1315 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L1315)

## mma_sm90_gmma · `MMA_64x64x16_F16F16F16_RS`

<a id="gate-e0eca236033d50e0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L474)

<a id="gate-85d727fdb33b24ee"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 474 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L474)

## mma_sm90_gmma · `MMA_64x64x16_F32BF16BF16_RS`

<a id="gate-e7f17d438b8dc763"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2606)

<a id="gate-2bcc1a1aaaf1c9b8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2606 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L2606)

## mma_sm90_gmma · `MMA_64x64x16_F32F16F16_RS`

<a id="gate-e0378bebb27a2ca5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1430 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1430)

<a id="gate-9670ae669dc2848e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1430 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L1430)

## mma_sm90_gmma · `MMA_64x8x16_F16F16F16_RS`

<a id="gate-1ff31fe74c5a2f71"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L190)

<a id="gate-7a0fea71bc19d735"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 190 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L190)

## mma_sm90_gmma · `MMA_64x8x16_F32BF16BF16_RS`

<a id="gate-9d7e91f13836df00"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2298)

<a id="gate-f9d57fcf68acb975"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2298 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L2298)

## mma_sm90_gmma · `MMA_64x8x16_F32F16F16_RS`

<a id="gate-40094067d6e02ea5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1122)

<a id="gate-f0557ff0af6baa7b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1122 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L1122)

## mma_sm90_gmma · `MMA_64x96x16_F16F16F16_RS`

<a id="gate-080c28e7d2aa655f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 584 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L584)

<a id="gate-874417358b78781f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 584 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L584)

## mma_sm90_gmma · `MMA_64x96x16_F32BF16BF16_RS`

<a id="gate-4843181545e2ff55"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2741 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2741)

<a id="gate-f33f1de5185ce7dc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2741 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L2741)

## mma_sm90_gmma · `MMA_64x96x16_F32F16F16_RS`

<a id="gate-4be1b70e576be942"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1565)

<a id="gate-1efcf1e83e88af36"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1565 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma.hpp#L1565)

## mma_sm90_gmma_ext · `MMA_64x104x16_F16F16F16_RS`

<a id="gate-7acf8747b2d1daaa"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 859 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L859)

<a id="gate-8641ec688279c624"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 859 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L859)

## mma_sm90_gmma_ext · `MMA_64x104x16_F32BF16BF16_RS`

<a id="gate-df3289d9076de806"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8354 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8354)

<a id="gate-703168cb8c0bc693"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8354 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L8354)

## mma_sm90_gmma_ext · `MMA_64x104x16_F32F16F16_RS`

<a id="gate-1d14e25338167a05"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4154)

<a id="gate-76f7aa64e2c5150e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4154 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L4154)

## mma_sm90_gmma_ext · `MMA_64x112x16_F16F16F16_RS`

<a id="gate-59a55043075d4f49"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 980 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L980)

<a id="gate-f3c42bffd80af7f6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 980 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L980)

## mma_sm90_gmma_ext · `MMA_64x112x16_F32BF16BF16_RS`

<a id="gate-6764e74a520a123a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8507 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8507)

<a id="gate-d286e79cabd88be7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8507 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L8507)

## mma_sm90_gmma_ext · `MMA_64x112x16_F32F16F16_RS`

<a id="gate-e11e5ee38138a04e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4307 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4307)

<a id="gate-b10c1da1fa487845"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4307 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L4307)

## mma_sm90_gmma_ext · `MMA_64x120x16_F16F16F16_RS`

<a id="gate-87cb49f005b121f5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1103)

<a id="gate-2020573d6fd27a2f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L1103)

## mma_sm90_gmma_ext · `MMA_64x120x16_F32BF16BF16_RS`

<a id="gate-0a6094c159dcb94b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8665 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8665)

<a id="gate-32cc1b360cf8c5da"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8665 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L8665)

## mma_sm90_gmma_ext · `MMA_64x120x16_F32F16F16_RS`

<a id="gate-58478f4034ba7546"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4465 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4465)

<a id="gate-639dac1b68cf012d"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4465 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L4465)

## mma_sm90_gmma_ext · `MMA_64x136x16_F16F16F16_RS`

<a id="gate-d197949d66f5fbd8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1231)

<a id="gate-2467c70d79e8a42a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1231 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L1231)

## mma_sm90_gmma_ext · `MMA_64x136x16_F32BF16BF16_RS`

<a id="gate-f82502c0b4ddfcdc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8831 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8831)

<a id="gate-520b14373b6c301c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8831 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L8831)

## mma_sm90_gmma_ext · `MMA_64x136x16_F32F16F16_RS`

<a id="gate-75327fb3f4684d17"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4631 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4631)

<a id="gate-1c70a0613573ec78"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4631 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L4631)

## mma_sm90_gmma_ext · `MMA_64x144x16_F16F16F16_RS`

<a id="gate-39306650c95d7a5b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1362)

<a id="gate-44a06f11fe94869b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1362 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L1362)

## mma_sm90_gmma_ext · `MMA_64x144x16_F32BF16BF16_RS`

<a id="gate-cfdce99477dd9a28"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9004 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L9004)

<a id="gate-24a85d8e28a9bf08"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9004 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L9004)

## mma_sm90_gmma_ext · `MMA_64x144x16_F32F16F16_RS`

<a id="gate-d13e7c6e9dceeefb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4804 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4804)

<a id="gate-4b2655d319341371"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4804 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L4804)

## mma_sm90_gmma_ext · `MMA_64x152x16_F16F16F16_RS`

<a id="gate-0fd2b0540af017e7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1495)

<a id="gate-fa9ecf2a38730a37"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1495 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L1495)

## mma_sm90_gmma_ext · `MMA_64x152x16_F32BF16BF16_RS`

<a id="gate-05f313507cb5ab34"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L9182)

<a id="gate-333c70fd0a24ab9d"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9182 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L9182)

## mma_sm90_gmma_ext · `MMA_64x152x16_F32F16F16_RS`

<a id="gate-d7d8e529fb038937"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4982 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4982)

<a id="gate-f23cc9bd2c0ceeb8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4982 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_ext.hpp#L4982)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
