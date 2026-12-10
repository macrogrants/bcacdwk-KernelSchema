# SM90 copy · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_traits_sm90_tma_swizzle · `::TMA::SmemSwizzleBase get_tma_swizzle_base`

<a id="gate-ce976d49a3ca2be4"></a> 当 `编译分支 1` 生效时，同时满足：（`4` 最大为 `M`）；（`M` 最大为 `6`）。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L97)

<a id="gate-afeaaec2871edc48"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L88)

<a id="gate-405326decbd89afa"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支，条件分支 (M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L92)

<a id="gate-57acc372761e8672"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@71275920 第 88 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L88)

<a id="gate-6b2b7f9691785d8f"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支，条件分支 (M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@71275920 第 92 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L92)

<a id="gate-717f2959d03224c3"></a> 当 `编译分支 1，前项的 else 分支` 生效时，`M` 必须等于 `4`。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L102)

<a id="gate-5c688a3d6ce818ad"></a> 当 `编译分支 1，前项的 else 分支` 生效时，`M` 必须等于 `4`。 [cutlass@71275920 第 102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L102)

<a id="gate-78b6ae04870931a7"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L89)

<a id="gate-6af12d14df4e1a08"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L89)

<a id="gate-bee0d75d2e94d070"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L83)

<a id="gate-f086a016dbbc5093"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@71275920 第 83 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L83)

## copy_traits_sm90_tma_swizzle · `::TMA::SmemSwizzleBits get_tma_swizzle_bits`

<a id="gate-26422108c19e3ed8"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@e8ecfad7 第 51 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L51)

<a id="gate-63f1217905ad910a"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@71275920 第 51 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L51)

<a id="gate-c395a3b2ff6fd47a"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@e8ecfad7 第 59 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L59)

<a id="gate-e4bbb59396a7d842"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@71275920 第 59 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L59)

<a id="gate-cd61c888263bd871"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)，前项的 else 分支` 生效时，`M` 必须小于 `0`。 [cutlass@e8ecfad7 第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L65)

<a id="gate-2bcf51cd4e62042b"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)，前项的 else 分支` 生效时，`M` 必须小于 `0`。 [cutlass@71275920 第 65 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L65)

[返回SM90 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
