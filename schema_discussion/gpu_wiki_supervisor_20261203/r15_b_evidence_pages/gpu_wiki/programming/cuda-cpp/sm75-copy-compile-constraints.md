# SM75 copy · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_sm75 · `::copy_ldsm`

<a id="gate-4589c73904b81812"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@e8ecfad7 第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L242)

<a id="gate-06bc737049a20f0e"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@71275920 第 242 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm75.hpp#L242)

## copy_sm75 · `::copy_ldsm_trans`

<a id="gate-f53779180a26c331"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@e8ecfad7 第 265 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L265)

<a id="gate-a0d6670880056b50"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@71275920 第 265 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm75.hpp#L265)

[返回SM75 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-813dcaf13)
