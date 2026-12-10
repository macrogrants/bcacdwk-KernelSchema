# SM60 gemm · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm60 · `Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::ColumnMajor, true >`

<a id="gate-a7837f8009e9e0cc"></a> `Shape::kM` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 103 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L103)

<a id="gate-e555ffe7ca9c12c8"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L103)

<a id="gate-a7c73890dbe361b6"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L103)

## mma_sm60 · `Mma_HFMA2 < Shape_, layout::ColumnMajor, layout::RowMajor, layout::ColumnMajor, true >`

<a id="gate-7d276f823620dc05"></a> `Shape::kM` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 292 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L292)

<a id="gate-28fc7cff92516f43"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@e8ecfad7 第 288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L288)

<a id="gate-3401ebaa1fca1de6"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@f3fde583 第 288 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L288)

## mma_sm60 · `Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::ColumnMajor, true >`

<a id="gate-61cf7f9273b17d0a"></a> `Shape::kM` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 477 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L477)

<a id="gate-6055101dad9e3cb1"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@e8ecfad7 第 468 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L468)

<a id="gate-1f85d989671f8c19"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@f3fde583 第 468 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L468)

## mma_sm60 · `Mma_HFMA2 < Shape_, layout::RowMajor, layout::ColumnMajor, layout::RowMajor, true >`

<a id="gate-50082446d578ba2d"></a> `Shape::kN` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 573 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L573)

<a id="gate-fd9f1849555b88e7"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@e8ecfad7 第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L562)

<a id="gate-6980b76fb9da42cd"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@f3fde583 第 562 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L562)

## mma_sm60 · `Mma_HFMA2 < Shape_, layout::RowMajor, layout::RowMajor, layout::ColumnMajor, true >`

<a id="gate-ef511e47aba11997"></a> `Shape::kM` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 669 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L669)

<a id="gate-3d397392550b9a7b"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@e8ecfad7 第 656 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L656)

<a id="gate-fbea9e58cf31f45c"></a> `Shape::kM` 可被 `2` 整除。 [cutlass@f3fde583 第 656 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L656)

## mma_sm60 · `Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::ColumnMajor, false >`

<a id="gate-e2882e8ad2525521"></a> `Shape::kK` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 943 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L943)

<a id="gate-55c8a36169bf947b"></a> `Shape::kK` 可被 `2` 整除。 [cutlass@e8ecfad7 第 926 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L926)

<a id="gate-ad9b1dd15bd2a858"></a> `Shape::kK` 可被 `2` 整除。 [cutlass@f3fde583 第 926 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L926)

## mma_sm60 · `Mma_HFMA2< Shape_, LayoutA, LayoutB, layout::RowMajor, false >`

<a id="gate-61a52febdfb0f43b"></a> `Shape::kK` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 858 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L858)

<a id="gate-b7a8b91eb2828cfd"></a> `Shape::kK` 可被 `2` 整除。 [cutlass@e8ecfad7 第 841 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L841)

<a id="gate-cec67246f9e2cfe0"></a> `Shape::kK` 可被 `2` 整除。 [cutlass@f3fde583 第 841 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L841)

## mma_sm60 · `Mma_HFMA2< Shape_, layout::ColumnMajor, layout::ColumnMajor, layout::RowMajor, true >`

<a id="gate-9260ee4e996a018a"></a> `Shape::kN` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 195 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L195)

<a id="gate-a7cf005a7138cd0e"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@e8ecfad7 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L193)

<a id="gate-161930de1201b867"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L193)

## mma_sm60 · `Mma_HFMA2< Shape_, layout::ColumnMajor, layout::RowMajor, layout::RowMajor, true >`

<a id="gate-59f142bb2a9a374e"></a> `Shape::kN` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 384 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L384)

<a id="gate-a2db5defe17a90d1"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@e8ecfad7 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L377)

<a id="gate-e0b5bbe2a94fa759"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@f3fde583 第 377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L377)

## mma_sm60 · `Mma_HFMA2< Shape_, layout::RowMajor, layout::RowMajor, layout::RowMajor, true >`

<a id="gate-a0b89fcf3deee9df"></a> `Shape::kN` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 766 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L766)

<a id="gate-76051be4a98b2ef6"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@e8ecfad7 第 751 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L751)

<a id="gate-f233a4ba416752af"></a> `Shape::kN` 可被 `2` 整除。 [cutlass@f3fde583 第 751 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L751)

[返回SM60 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-152dc6c17)
