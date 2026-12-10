# SM90 mma · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90_gmma_sparse_ext · `GMMA_64x200x32_F32F16F16_RS`

<a id="gate-9c78b1be4f402608"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6367 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6367)

<a id="gate-0c3587d8f98bdb29"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6367 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6367)

## mma_sm90_gmma_sparse_ext · `GMMA_64x208x32_F16F16F16_RS`

<a id="gate-cde1416f0d57204c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2538 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2538)

<a id="gate-2bcdf1048c44bda4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2538 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2538)

## mma_sm90_gmma_sparse_ext · `GMMA_64x208x32_F32BF16BF16_RS`

<a id="gate-a785ff42af18eb48"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 11030 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11030)

<a id="gate-cdc88eb83d1b78aa"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 11030 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11030)

## mma_sm90_gmma_sparse_ext · `GMMA_64x208x32_F32F16F16_RS`

<a id="gate-7d90c055ebc0d9ec"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6590 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6590)

<a id="gate-0079ae35d6ba1c22"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6590 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6590)

## mma_sm90_gmma_sparse_ext · `GMMA_64x216x32_F16F16F16_RS`

<a id="gate-4836fe81688fe4d7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2701 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2701)

<a id="gate-39d702e799cef891"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2701 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2701)

## mma_sm90_gmma_sparse_ext · `GMMA_64x216x32_F32BF16BF16_RS`

<a id="gate-c20f7d3900d49e36"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 11258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11258)

<a id="gate-236c999b42611685"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 11258 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11258)

## mma_sm90_gmma_sparse_ext · `GMMA_64x216x32_F32F16F16_RS`

<a id="gate-1314ec20d465ffe3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6818 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6818)

<a id="gate-558b008f905d1c35"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6818 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6818)

## mma_sm90_gmma_sparse_ext · `GMMA_64x224x32_F16F16F16_RS`

<a id="gate-dfefe912eaabb4f3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2866 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2866)

<a id="gate-1277f3772104ab2e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2866 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2866)

## mma_sm90_gmma_sparse_ext · `GMMA_64x224x32_F32BF16BF16_RS`

<a id="gate-6741e140e367b6d5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 11491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11491)

<a id="gate-9671580a2f587fc3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 11491 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11491)

## mma_sm90_gmma_sparse_ext · `GMMA_64x224x32_F32F16F16_RS`

<a id="gate-9356da06749723b2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7051 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7051)

<a id="gate-4aae169cb6c1dcee"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7051 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7051)

## mma_sm90_gmma_sparse_ext · `GMMA_64x232x32_F16F16F16_RS`

<a id="gate-7e698b9ed8439b36"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3034 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3034)

<a id="gate-092dd60e1f5bbec2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3034 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3034)

## mma_sm90_gmma_sparse_ext · `GMMA_64x232x32_F32BF16BF16_RS`

<a id="gate-74c908a009440d09"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 11729 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11729)

<a id="gate-3307d77bd509df87"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 11729 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11729)

## mma_sm90_gmma_sparse_ext · `GMMA_64x232x32_F32F16F16_RS`

<a id="gate-2a2b28b267bfca90"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7289)

<a id="gate-0c7acb9c7887e18a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7289 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7289)

## mma_sm90_gmma_sparse_ext · `GMMA_64x240x32_F16F16F16_RS`

<a id="gate-6d20ab10e746b4e5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3205)

<a id="gate-d9688c3468bfadfc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3205 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3205)

## mma_sm90_gmma_sparse_ext · `GMMA_64x240x32_F32BF16BF16_RS`

<a id="gate-e8cf2cc1214e2aae"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 11972 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11972)

<a id="gate-3f1bda6503f4bbc8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 11972 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11972)

## mma_sm90_gmma_sparse_ext · `GMMA_64x240x32_F32F16F16_RS`

<a id="gate-972ff3fe85fc7dd9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7532)

<a id="gate-6eb39b90b942536e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7532 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7532)

## mma_sm90_gmma_sparse_ext · `GMMA_64x248x32_F16F16F16_RS`

<a id="gate-cfbfe5f3f1ffcdf8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3378 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3378)

<a id="gate-fa2b59f5c99c828b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3378 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3378)

## mma_sm90_gmma_sparse_ext · `GMMA_64x248x32_F32BF16BF16_RS`

<a id="gate-180c75de1c7628fc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 12220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12220)

<a id="gate-2159a098ca6a803a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 12220 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12220)

## mma_sm90_gmma_sparse_ext · `GMMA_64x248x32_F32F16F16_RS`

<a id="gate-693431048052856f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7780 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7780)

<a id="gate-70dcca0e414bb414"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7780 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7780)

## mma_sm90_gmma_sparse_ext · `GMMA_64x24x32_F16F16F16_RS`

<a id="gate-2ccae7ef8fd9e264"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L114)

<a id="gate-3cb58a20a8019d15"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 114 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L114)

## mma_sm90_gmma_sparse_ext · `GMMA_64x24x32_F32BF16BF16_RS`

<a id="gate-d84a35c5f6f52cae"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7961 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7961)

<a id="gate-af2d3de26cb16d23"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7961 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7961)

## mma_sm90_gmma_sparse_ext · `GMMA_64x24x32_F32F16F16_RS`

<a id="gate-b6abd00b689f3d24"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3521 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3521)

<a id="gate-656346f6852c49c2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3521 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3521)

## mma_sm90_gmma_sparse_ext · `GMMA_64x40x32_F16F16F16_RS`

<a id="gate-e54d275559027b1c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L222)

<a id="gate-c843f2c43aab7194"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 222 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L222)

## mma_sm90_gmma_sparse_ext · `GMMA_64x40x32_F32BF16BF16_RS`

<a id="gate-a49df63b7a346354"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8077 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8077)

<a id="gate-e36062951ddb9101"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8077 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8077)

## mma_sm90_gmma_sparse_ext · `GMMA_64x40x32_F32F16F16_RS`

<a id="gate-0003acf9825641c9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3637 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3637)

<a id="gate-5c3ec4dfc93d96fb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3637 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3637)

## mma_sm90_gmma_sparse_ext · `GMMA_64x48x32_F16F16F16_RS`

<a id="gate-efb0e1749d752c84"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 333 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L333)

<a id="gate-215a42d7ffa82e1a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 333 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L333)

## mma_sm90_gmma_sparse_ext · `GMMA_64x48x32_F32BF16BF16_RS`

<a id="gate-0ede3dd8ee394f72"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8200)

<a id="gate-d358ff6dfb60a373"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8200 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8200)

## mma_sm90_gmma_sparse_ext · `GMMA_64x48x32_F32F16F16_RS`

<a id="gate-51bbe1c63279d10b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3760 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3760)

<a id="gate-1872752a50602be7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3760 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3760)

## mma_sm90_gmma_sparse_ext · `GMMA_64x56x32_F16F16F16_RS`

<a id="gate-ddaddd9547ddd466"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 446 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L446)

<a id="gate-b516c1ee5bff5b1c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 446 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L446)

## mma_sm90_gmma_sparse_ext · `GMMA_64x56x32_F32BF16BF16_RS`

<a id="gate-021b338d50ee035b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8328)

<a id="gate-5674255c9e9209ce"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8328 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8328)

## mma_sm90_gmma_sparse_ext · `GMMA_64x56x32_F32F16F16_RS`

<a id="gate-92fd4968d8a5fbe4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3888 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3888)

<a id="gate-77bb65e19b8446b7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3888 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3888)

## mma_sm90_gmma_sparse_ext · `GMMA_64x72x32_F16F16F16_RS`

<a id="gate-f2536a5b37846b36"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 564 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L564)

<a id="gate-503b7c1b9a748e12"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 564 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L564)

## mma_sm90_gmma_sparse_ext · `GMMA_64x72x32_F32BF16BF16_RS`

<a id="gate-fbd8677bfbbdf839"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8464 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8464)

<a id="gate-f8c6fca6f2f69914"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8464 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8464)

## mma_sm90_gmma_sparse_ext · `GMMA_64x72x32_F32F16F16_RS`

<a id="gate-ee24a8f1b551b169"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4024 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4024)

<a id="gate-2220c80f9fae5788"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4024 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4024)

## mma_sm90_gmma_sparse_ext · `GMMA_64x80x32_F16F16F16_RS`

<a id="gate-09a2652b69d73d6e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 685 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L685)

<a id="gate-f7784c2119d69313"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 685 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L685)

## mma_sm90_gmma_sparse_ext · `GMMA_64x80x32_F32BF16BF16_RS`

<a id="gate-a9e1e3f11c5e77bb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8607 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8607)

<a id="gate-b7e3aa71cd09329c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8607 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8607)

## mma_sm90_gmma_sparse_ext · `GMMA_64x80x32_F32F16F16_RS`

<a id="gate-5278d562f3995134"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4167)

<a id="gate-f618bf285dc5463d"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4167 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4167)

## mma_sm90_gmma_sparse_ext · `GMMA_64x88x32_F16F16F16_RS`

<a id="gate-84c163ea692f50cc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 808 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L808)

<a id="gate-16d8c40659e374fb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 808 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L808)

## mma_sm90_gmma_sparse_ext · `GMMA_64x88x32_F32BF16BF16_RS`

<a id="gate-e322b2cff4f50f49"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8755 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8755)

<a id="gate-3b781ea8b6fef376"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8755 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8755)

## mma_sm90_gmma_sparse_ext · `GMMA_64x88x32_F32F16F16_RS`

<a id="gate-f8a1a82e516f2afb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4315)

<a id="gate-18830fb7ec1e718f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4315 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4315)

## mma_traits_sm90_gmma · `::DescriptorIterator recast_ptr`

<a id="gate-d2e7de96b22622f0"></a> `NewT`、`uint64_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 345 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L345)

<a id="gate-99b86ae0826a7235"></a> `NewT`、`uint64_t` 必须满足“类型相同”。 [cutlass@71275920 第 345 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L345)

## mma_traits_sm90_gmma · `::GmmaDescriptor make_gmma_desc`

<a id="gate-15c5f212f6e27b9f"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `Major::MN`）；（`MajorMode` 必须不同于 `Major::K`）。 [cutlass@e8ecfad7 第 294 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L294)

<a id="gate-98f217ba737aa9ee"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `Major::MN`）；（`MajorMode` 必须不同于 `Major::K`）。 [cutlass@71275920 第 294 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L294)

<a id="gate-769cc72bce18fc24"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@e8ecfad7 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L202)

<a id="gate-24067bd2575ec027"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@71275920 第 202 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L202)

<a id="gate-d361be608b77632b"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@e8ecfad7 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L245)

<a id="gate-3dbf89310a8ca630"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@e8ecfad7 第 279 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L279)

<a id="gate-0163994fa1fa9b60"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@71275920 第 245 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L245)

<a id="gate-6f7d4a1075e230c1"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@71275920 第 279 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L279)

<a id="gate-175932e164b15b1a"></a> `TEngine` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L201)

<a id="gate-41175625d2d9d9b1"></a> `TEngine` 必须满足共享内存条件。 [cutlass@71275920 第 201 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L201)

<a id="gate-6ffb9745c644e3b4"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L270)

<a id="gate-66bc1459ac6d52d1"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 270 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L270)

<a id="gate-2bd3882a1088ead8"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(256 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(128 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(512 / sizeof_bits<value_type>::value)>{}`）。 [cutlass@e8ecfad7 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L236)

<a id="gate-aba8003824ad743d"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(256 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(128 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(512 / sizeof_bits<value_type>::value)>{}`）。 [cutlass@71275920 第 236 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L236)

<a id="gate-f26a72d0a317f2cf"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<2>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<4>{}`）。 [cutlass@e8ecfad7 第 272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L272)

<a id="gate-978d92401fa40301"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<2>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<4>{}`）。 [cutlass@71275920 第 272 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L272)

<a id="gate-ec3186877bd8e5cd"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@e8ecfad7 第 249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L249)

<a id="gate-8526801b3cd22e34"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@e8ecfad7 第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L283)

<a id="gate-facb8fad2692f6c4"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@71275920 第 249 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L249)

<a id="gate-becdf31a33f939b1"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@71275920 第 283 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L283)

<a id="gate-32b6e858156ab3f3"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@e8ecfad7 第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L252)

<a id="gate-d4edf15c3a4ce4f2"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@e8ecfad7 第 286 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L286)

<a id="gate-ae83dabaa23bae2b"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@71275920 第 252 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L252)

<a id="gate-16fa30c3bfc640fc"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@71275920 第 286 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L286)

## mma_traits_sm90_gmma · `::layout_type`

<a id="gate-749c38d5be481c56"></a> 同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L142)

<a id="gate-8e02c908fbf2db6d"></a> 同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@71275920 第 142 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L142)

<a id="gate-4d8b4ece373c901b"></a> `M` 必须等于 `4`。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L141)

<a id="gate-72491b52a3cf4a9f"></a> `M` 必须等于 `4`。 [cutlass@71275920 第 141 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L141)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
