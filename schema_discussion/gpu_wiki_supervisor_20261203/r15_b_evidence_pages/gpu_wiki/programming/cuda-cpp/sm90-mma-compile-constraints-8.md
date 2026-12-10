# SM90 mma · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90_gmma_sparse · `GMMA_64x128x32_F32BF16BF16_RS`

<a id="gate-3052b3faef42ab69"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3028 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3028)

<a id="gate-7dad83e9f24b8bc3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3028 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3028)

## mma_sm90_gmma_sparse · `GMMA_64x128x32_F32F16F16_RS`

<a id="gate-bda2f023705be551"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1772 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1772)

<a id="gate-f57a41cdcf9e213f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1772 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1772)

## mma_sm90_gmma_sparse · `GMMA_64x16x32_F16F16F16_RS`

<a id="gate-26d78cdfc0abeda2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L213)

<a id="gate-aeddc93631d1a1a3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L213)

## mma_sm90_gmma_sparse · `GMMA_64x16x32_F32BF16BF16_RS`

<a id="gate-af69182769c2adce"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2483)

<a id="gate-a1491e9a4ebedd3b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2483 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2483)

## mma_sm90_gmma_sparse · `GMMA_64x16x32_F32F16F16_RS`

<a id="gate-32148d684556da95"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1227)

<a id="gate-f72bb18b933c1aab"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1227 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1227)

## mma_sm90_gmma_sparse · `GMMA_64x192x32_F16F16F16_RS`

<a id="gate-26875e30d3808b10"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 821 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L821)

<a id="gate-ace9ca9b2dc7e8c9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 821 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L821)

## mma_sm90_gmma_sparse · `GMMA_64x192x32_F32BF16BF16_RS`

<a id="gate-054800270dd111ea"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3223)

<a id="gate-8722ba8be893758c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3223 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3223)

## mma_sm90_gmma_sparse · `GMMA_64x192x32_F32F16F16_RS`

<a id="gate-201a4363cad9100a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1967 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1967)

<a id="gate-c2961c62fe2e942e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1967 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1967)

## mma_sm90_gmma_sparse · `GMMA_64x256x32_F16F16F16_RS`

<a id="gate-84f465a6ee72d5a1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 986 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L986)

<a id="gate-69c7444bff2b68fd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 986 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L986)

## mma_sm90_gmma_sparse · `GMMA_64x256x32_F32BF16BF16_RS`

<a id="gate-d8b576ac60759b57"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3458)

<a id="gate-b53d895502277712"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3458 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3458)

## mma_sm90_gmma_sparse · `GMMA_64x256x32_F32F16F16_RS`

<a id="gate-eb2dc603ac8a8d1f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2202)

<a id="gate-7d6d6cd7e7260ed4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2202 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2202)

## mma_sm90_gmma_sparse · `GMMA_64x32x32_F16F16F16_RS`

<a id="gate-902c4bedb8fb7eb3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L316)

<a id="gate-d9b970ce3ba558c4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 316 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L316)

## mma_sm90_gmma_sparse · `GMMA_64x32x32_F32BF16BF16_RS`

<a id="gate-da45b0baff30d696"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2593 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2593)

<a id="gate-6f645bda9cee7887"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2593 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2593)

## mma_sm90_gmma_sparse · `GMMA_64x32x32_F32F16F16_RS`

<a id="gate-f544dcf8d0e380f3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1337)

<a id="gate-9b15650b242be6fa"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1337 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1337)

## mma_sm90_gmma_sparse · `GMMA_64x64x32_F16F16F16_RS`

<a id="gate-23a685c155a07945"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 426 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L426)

<a id="gate-e3b8cea8c2d2e7c7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 426 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L426)

## mma_sm90_gmma_sparse · `GMMA_64x64x32_F32BF16BF16_RS`

<a id="gate-b97d7d4f2b184661"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2718 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2718)

<a id="gate-19870e699155e9e8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2718 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2718)

## mma_sm90_gmma_sparse · `GMMA_64x64x32_F32F16F16_RS`

<a id="gate-842f26b266fe7b1e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1462 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1462)

<a id="gate-41d6d84be283855e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1462 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1462)

## mma_sm90_gmma_sparse · `GMMA_64x8x32_F16F16F16_RS`

<a id="gate-28eac0ad1f5ef2f5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L112)

<a id="gate-c2794856748167e8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 112 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L112)

## mma_sm90_gmma_sparse · `GMMA_64x8x32_F32BF16BF16_RS`

<a id="gate-f871033adb1be5d1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2380 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2380)

<a id="gate-3e8e05aa17977f3a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2380 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2380)

## mma_sm90_gmma_sparse · `GMMA_64x8x32_F32F16F16_RS`

<a id="gate-4f0edb7bef9ff5ed"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1124)

<a id="gate-ab41061f4f1b5eb9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1124 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1124)

## mma_sm90_gmma_sparse · `GMMA_64x96x32_F16F16F16_RS`

<a id="gate-8fcfda3749a10ed9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 546 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L546)

<a id="gate-30956cbdfc1b885a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 546 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L546)

## mma_sm90_gmma_sparse · `GMMA_64x96x32_F32BF16BF16_RS`

<a id="gate-d6f36fa1b8042707"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2863 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2863)

<a id="gate-99f3d39c1a278c76"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2863 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2863)

## mma_sm90_gmma_sparse · `GMMA_64x96x32_F32F16F16_RS`

<a id="gate-65cc871aac0d68f7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1607 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1607)

<a id="gate-6c49646ef9c0e07c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1607 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1607)

## mma_sm90_gmma_sparse_ext · `GMMA_64x104x32_F16F16F16_RS`

<a id="gate-110e1da2381e84e3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 936 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L936)

<a id="gate-b560b1b81d0a6577"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 936 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L936)

## mma_sm90_gmma_sparse_ext · `GMMA_64x104x32_F32BF16BF16_RS`

<a id="gate-d68984195b4af607"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8911 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8911)

<a id="gate-63bee8dbd61f1c8c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8911 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8911)

## mma_sm90_gmma_sparse_ext · `GMMA_64x104x32_F32F16F16_RS`

<a id="gate-44600769af36c15c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4471 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4471)

<a id="gate-57126fdba504a27a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4471 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4471)

## mma_sm90_gmma_sparse_ext · `GMMA_64x112x32_F16F16F16_RS`

<a id="gate-d0445ce4b6d84f7f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1067 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1067)

<a id="gate-c591442781ae4be1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1067 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1067)

## mma_sm90_gmma_sparse_ext · `GMMA_64x112x32_F32BF16BF16_RS`

<a id="gate-c44dd1c1a16405f7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9074 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9074)

<a id="gate-9a58001f5003ab5e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9074 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9074)

## mma_sm90_gmma_sparse_ext · `GMMA_64x112x32_F32F16F16_RS`

<a id="gate-dc0bbf8d1a430e8b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4634)

<a id="gate-50280fef4af237fb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4634 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4634)

## mma_sm90_gmma_sparse_ext · `GMMA_64x120x32_F16F16F16_RS`

<a id="gate-8d0373184704322a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1200)

<a id="gate-aa67891e9c2326cd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1200 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1200)

## mma_sm90_gmma_sparse_ext · `GMMA_64x120x32_F32BF16BF16_RS`

<a id="gate-4e249ae4ae676965"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9242)

<a id="gate-740cbbe22bef7cd0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9242 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9242)

## mma_sm90_gmma_sparse_ext · `GMMA_64x120x32_F32F16F16_RS`

<a id="gate-4e5c6022b06e8635"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4802 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4802)

<a id="gate-843075713da984b6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4802 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4802)

## mma_sm90_gmma_sparse_ext · `GMMA_64x136x32_F16F16F16_RS`

<a id="gate-3d983918a7c5fe0b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1338)

<a id="gate-35c38769aa877859"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1338 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1338)

## mma_sm90_gmma_sparse_ext · `GMMA_64x136x32_F32BF16BF16_RS`

<a id="gate-22763377ad02df74"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9418)

<a id="gate-500baa8ff872f1d1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9418 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9418)

## mma_sm90_gmma_sparse_ext · `GMMA_64x136x32_F32F16F16_RS`

<a id="gate-6d214464134522dc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4978 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4978)

<a id="gate-a2a8389a7903bc06"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4978 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4978)

## mma_sm90_gmma_sparse_ext · `GMMA_64x144x32_F16F16F16_RS`

<a id="gate-dd8036b5f4c7b917"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1479 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1479)

<a id="gate-a1785106a119d47f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1479 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1479)

## mma_sm90_gmma_sparse_ext · `GMMA_64x144x32_F32BF16BF16_RS`

<a id="gate-b51ad1f872d94aa3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9601 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9601)

<a id="gate-1e56466f8b874da5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9601 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9601)

## mma_sm90_gmma_sparse_ext · `GMMA_64x144x32_F32F16F16_RS`

<a id="gate-a29ae3b57c0821b8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5161)

<a id="gate-b9b61e7c32b68cb8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5161 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5161)

## mma_sm90_gmma_sparse_ext · `GMMA_64x152x32_F16F16F16_RS`

<a id="gate-9b62f0df5f31fd67"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1622 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1622)

<a id="gate-912ec3c1863d4ada"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1622 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1622)

## mma_sm90_gmma_sparse_ext · `GMMA_64x152x32_F32BF16BF16_RS`

<a id="gate-adb00a33c96f6974"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9789 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9789)

<a id="gate-34daee80c3a00f96"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9789 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9789)

## mma_sm90_gmma_sparse_ext · `GMMA_64x152x32_F32F16F16_RS`

<a id="gate-a830032f501a6da1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5349 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5349)

<a id="gate-1ca89e77fef14694"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5349 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5349)

## mma_sm90_gmma_sparse_ext · `GMMA_64x160x32_F16F16F16_RS`

<a id="gate-70fa03513c2139d0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1767 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1767)

<a id="gate-d2b8088212470825"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1767 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1767)

## mma_sm90_gmma_sparse_ext · `GMMA_64x160x32_F32BF16BF16_RS`

<a id="gate-29387b4c571a57cc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9982 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9982)

<a id="gate-34642d85985da288"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9982 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9982)

## mma_sm90_gmma_sparse_ext · `GMMA_64x160x32_F32F16F16_RS`

<a id="gate-8959c24d5828907e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5542 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5542)

<a id="gate-cef931bf0a7281ce"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5542 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5542)

## mma_sm90_gmma_sparse_ext · `GMMA_64x168x32_F16F16F16_RS`

<a id="gate-d11bd2a3ec6296c1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 1915 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1915)

<a id="gate-60d224d1463efa1b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 1915 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1915)

## mma_sm90_gmma_sparse_ext · `GMMA_64x168x32_F32BF16BF16_RS`

<a id="gate-74035093e6cc221c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 10180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10180)

<a id="gate-db139286c6a9b960"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 10180 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10180)

## mma_sm90_gmma_sparse_ext · `GMMA_64x168x32_F32F16F16_RS`

<a id="gate-ebcaaa8927a5a4fd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5740 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5740)

<a id="gate-3568f6a3bf42a709"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5740 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5740)

## mma_sm90_gmma_sparse_ext · `GMMA_64x176x32_F16F16F16_RS`

<a id="gate-c15f706af4c5f7b5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2066)

<a id="gate-dcd8256f51032eec"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2066 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2066)

## mma_sm90_gmma_sparse_ext · `GMMA_64x176x32_F32BF16BF16_RS`

<a id="gate-28be43ab457f57d5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 10383 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10383)

<a id="gate-9922c3594aae7f42"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 10383 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10383)

## mma_sm90_gmma_sparse_ext · `GMMA_64x176x32_F32F16F16_RS`

<a id="gate-b5252828a61631ae"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5943 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5943)

<a id="gate-27baeea23028a0e3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5943 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5943)

## mma_sm90_gmma_sparse_ext · `GMMA_64x184x32_F16F16F16_RS`

<a id="gate-0acd94abee738b75"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2219)

<a id="gate-4d48c0946dc2b38c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2219 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2219)

## mma_sm90_gmma_sparse_ext · `GMMA_64x184x32_F32BF16BF16_RS`

<a id="gate-f8d1d89b3aaa38cd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 10591 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10591)

<a id="gate-fe0ded637ba13891"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 10591 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10591)

## mma_sm90_gmma_sparse_ext · `GMMA_64x184x32_F32F16F16_RS`

<a id="gate-d1594e3623b058ca"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6151)

<a id="gate-4f8acd5b60bd6978"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6151 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6151)

## mma_sm90_gmma_sparse_ext · `GMMA_64x200x32_F16F16F16_RS`

<a id="gate-1f9bc659159e9b62"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2377)

<a id="gate-2eb50952d5ce587c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2377 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2377)

## mma_sm90_gmma_sparse_ext · `GMMA_64x200x32_F32BF16BF16_RS`

<a id="gate-1a76e0695e77810b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 10807 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10807)

<a id="gate-b5d154f13f5a32b8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 10807 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10807)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
