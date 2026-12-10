# SM80 copy · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_sm80 · `SM80_CP_ASYNC_CACHEALWAYS`

<a id="gate-b85cb5d72a82fe8a"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cutlass@e8ecfad7 第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L53)

<a id="gate-44171f01d9e24e34"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cutlass@71275920 第 53 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L53)

<a id="gate-855542c5c69bdf13"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@e8ecfad7 第 52 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L52)

<a id="gate-1c99defbe44579c3"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@71275920 第 52 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L52)

## copy_sm80 · `SM80_CP_ASYNC_CACHEALWAYS_ZFILL`

<a id="gate-e78d6b12dd04d9fc"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L107)

<a id="gate-d7937e0942210096"></a> 以下任选一项：（`TS 的字节数` 必须等于 `4`）；（`TS 的字节数` 必须等于 `8`）；（`TS 的字节数` 必须等于 `16`）。 [cutlass@71275920 第 107 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L107)

<a id="gate-259394919fa3f5b4"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L106)

<a id="gate-66c379686313a324"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L106)

## copy_sm80 · `SM80_CP_ASYNC_CACHEGLOBAL`

<a id="gate-b185511da7d06e0d"></a> `TS 的字节数` 必须等于 `16`。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L80)

<a id="gate-f31e961bc3fbc2c0"></a> `TS 的字节数` 必须等于 `16`。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L80)

<a id="gate-a01d6a64ab2972a0"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L79)

<a id="gate-cc3fee384e939a83"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L79)

## copy_sm80 · `SM80_CP_ASYNC_CACHEGLOBAL_ZFILL`

<a id="gate-933b2b7902ecc899"></a> `TS 的字节数` 必须等于 `16`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L137)

<a id="gate-62c0a6f10ccefa0f"></a> `TS 的字节数` 必须等于 `16`。 [cutlass@71275920 第 137 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L137)

<a id="gate-d18ab1370dc7c662"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L136)

<a id="gate-ff96989164b7e716"></a> `TS 的字节数` 必须等于 `TD 的字节数`。 [cutlass@71275920 第 136 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm80.hpp#L136)

## copy_traits_sm80 · `Copy_Traits<SM80_CP_ASYNC_CACHEALWAYS_ZFILL<S,D>>::copy_unpack`

<a id="gate-a9d14037a7fded1c"></a> `TS` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L104)

<a id="gate-ed37429e3ea72420"></a> `TS` 必须满足全局存储条件。 [cutlass@71275920 第 104 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L104)

<a id="gate-ae7083c424adc8ac"></a> `TD` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L105)

<a id="gate-ab0238eb8ea94d4d"></a> `TD` 必须满足共享内存条件。 [cutlass@71275920 第 105 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L105)

<a id="gate-6a260a9ee352cd11"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L112)

<a id="gate-29a84e72b1a86ca3"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 112 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L112)

<a id="gate-45094a03518fa00c"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L110)

<a id="gate-a7902fc49b9bea1f"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 110 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L110)

## copy_traits_sm80 · `Copy_Traits<SM80_CP_ASYNC_CACHEGLOBAL_ZFILL<S,D>>::copy_unpack`

<a id="gate-254042c9091619da"></a> `TS` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L152)

<a id="gate-8737709b791dc3cf"></a> `TS` 必须满足全局存储条件。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L152)

<a id="gate-d003be87b90918cc"></a> `TD` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L153)

<a id="gate-dce792a4fd0caeb6"></a> `TD` 必须满足共享内存条件。 [cutlass@71275920 第 153 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L153)

<a id="gate-78d1fba135a51e80"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L160)

<a id="gate-e90a2b004fcf2757"></a> `size(rD)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L160)

<a id="gate-6e9f268d445d9fb9"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm80.hpp#L158)

<a id="gate-0977aca00fb0a414"></a> `size(rS)` 必须等于 `Int<1>{}`。 [cutlass@71275920 第 158 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm80.hpp#L158)

[返回SM80 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
