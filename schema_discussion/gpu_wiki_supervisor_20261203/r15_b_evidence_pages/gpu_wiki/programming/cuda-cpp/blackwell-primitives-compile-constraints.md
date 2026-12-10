# BLACKWELL primitives · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## common · `::tmem_load`

<a id="gate-afab6d3dc6ead1f5"></a> `TD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/common.cuh#L89)

<a id="gate-c8e0020f54298f02"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cutlass@e8ecfad7 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/common.cuh#L95)

## common · `::tmem_store`

<a id="gate-334729efca10416b"></a> `TS` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/common.cuh#L113)

<a id="gate-ee09c9cd6e1c1be2"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/common.cuh#L119)

## tgv_gqa · `::EPILOG_warp`

<a id="gate-82bcb76bea525796"></a> `(CTA_kvL / (CTA_qHLocal * CTA_qL))` 最大为 `32`。 [cutlass@e8ecfad7 第 981 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L981)

<a id="gate-8f679dbe74450ae1"></a> `(CTA_kvL / (CTA_qHLocal * CTA_qL))` 最大为 `32`。 [cutlass@73c59c05 第 1064 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1064)

<a id="gate-4ebb9da851b797d6"></a> `CTA_dH` 最大为 `(NumEpilogWarps * 32)`。 [cutlass@e8ecfad7 第 1016 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1016)

<a id="gate-30e67a4a844ec650"></a> `CTA_dH` 最大为 `(NumEpilogWarps * 32)`。 [cutlass@73c59c05 第 1099 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1099)

<a id="gate-0647ec9c28b61a6d"></a> `CTA_kvL % (CTA_qHLocal * CTA_qL)` 必须等于 `0`。 [cutlass@e8ecfad7 第 980 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L980)

<a id="gate-3845c433298ef1d4"></a> `CTA_kvL % (CTA_qHLocal * CTA_qL)` 必须等于 `0`。 [cutlass@73c59c05 第 1063 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1063)

<a id="gate-53be03767760df3b"></a> `CTA_qHLocal * CTA_qL` 可被 `NumReductionCTA` 整除。 [cutlass@e8ecfad7 第 1136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1136)

<a id="gate-3ec83abf08d3f835"></a> `CTA_qHLocal * CTA_qL` 可被 `NumReductionCTA` 整除。 [cutlass@73c59c05 第 1219 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1219)

<a id="gate-cebcea7305814ded"></a> `MaxSplits` 最大为 `32`。 [cutlass@e8ecfad7 第 1261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1261)

<a id="gate-357a6a31e6778f9a"></a> `MaxSplits` 最大为 `32`。 [cutlass@73c59c05 第 1344 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1344)

<a id="gate-fb98b3c4bf55e60a"></a> 当 `条件分支 (work_tile_info.is_valid())` 生效时，`NumEpilogWarps` 必须等于 `4`。 [cutlass@e8ecfad7 第 1466 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1466)

<a id="gate-f42ec3e5327aede6"></a> 当 `条件分支 (work_tile_info.is_valid())` 生效时，`NumEpilogWarps` 必须等于 `4`。 [cutlass@73c59c05 第 1545 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1545)

<a id="gate-82667a2421caaeda"></a> `size(sSink)` 必须小于 `NumEpilogWarps * 32`。 [cutlass@e8ecfad7 第 1179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1179)

<a id="gate-dfa8ebfa4dd65bb9"></a> `size(sSink)` 必须小于 `NumEpilogWarps * 32`。 [cutlass@73c59c05 第 1262 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1262)

## tgv_gqa · `::MMA_warp`

<a id="gate-3c13092db5bd67ba"></a> `(Acc1_col_max & (Acc1_col_max - 1))` 必须等于 `0`。 [cutlass@e8ecfad7 第 802 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L802)

<a id="gate-bf195e4c54168d32"></a> `(Acc1_col_max & (Acc1_col_max - 1))` 必须等于 `0`。 [cutlass@73c59c05 第 889 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L889)

<a id="gate-4c5aee909230f1b2"></a> `(Acc1_col_max + Acc2_col_max)` 必须小于 `TmemAllocator::Sm100TmemCapacityColumns / 2`。 [cutlass@e8ecfad7 第 809 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L809)

<a id="gate-e7475cef5532f1bb"></a> `(Acc1_col_max + Acc2_col_max)` 必须小于 `TmemAllocator::Sm100TmemCapacityColumns / 2`。 [cutlass@73c59c05 第 896 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L896)

<a id="gate-bfde0e821b33cb76"></a> `(Acc2_col_max & (Acc2_col_max - 1))` 必须等于 `0`。 [cutlass@e8ecfad7 第 806 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L806)

<a id="gate-c0025e67942d0c95"></a> `(Acc2_col_max & (Acc2_col_max - 1))` 必须等于 `0`。 [cutlass@73c59c05 第 893 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L893)

## tgv_gqa · `::gqa_host`

<a id="gate-658730186435e27e"></a> `((CTA_qHLocal * CTA_qL) % 8)` 必须等于 `0`。 [cutlass@e8ecfad7 第 1912 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1912)

<a id="gate-025e24b4c17eb711"></a> `((CTA_qHLocal * CTA_qL) % 8)` 必须等于 `0`。 [cutlass@73c59c05 第 1991 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1991)

<a id="gate-774aafeae88ea1d0"></a> `((CTA_qHLocal * CTA_qL) % NumReductionCTA)` 必须等于 `0`。 [cutlass@e8ecfad7 第 1888 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1888)

<a id="gate-5f0fce67dde3a576"></a> `((CTA_qHLocal * CTA_qL) % NumReductionCTA)` 必须等于 `0`。 [cutlass@73c59c05 第 1968 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1968)

<a id="gate-54c14f0a10f77bfa"></a> 以下任选一项：（`CTA_dH` 必须等于 `128`）；（`CTA_dH` 必须等于 `64`）。 [cutlass@e8ecfad7 第 1914 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1914)

<a id="gate-d1e51e408ef45bbf"></a> 以下任选一项：（`CTA_dH` 必须等于 `128`）；（`CTA_dH` 必须等于 `64`）。 [cutlass@73c59c05 第 1993 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1993)

<a id="gate-4490ea26c569b3eb"></a> `BMM1_DMA_Stage` 最小为 `BMM2_DMA_Stage`。 [cutlass@e8ecfad7 第 2033 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2033)

<a id="gate-fb28eff87572a29d"></a> `BMM1_DMA_Stage` 最小为 `BMM2_DMA_Stage`。 [cutlass@73c59c05 第 2112 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2112)

<a id="gate-365709bad4dae1d3"></a> `CTA_kvL` 必须等于 `128`。 [cutlass@e8ecfad7 第 1911 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1911)

<a id="gate-105648c18e5c9b72"></a> `CTA_kvL` 必须等于 `128`。 [cutlass@73c59c05 第 1990 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1990)

## tgv_gqa · `::make_bmm2_tmem_load_t_dH_layout`

<a id="gate-2904b70ae2c707bb"></a> 当 `条件分支 (CTA_dH == 64)，前项的 else 分支，条件分支 (CTA_dH == 128)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L501)

<a id="gate-b4778dfbba439394"></a> 当 `条件分支 (CTA_dH == 64)，前项的 else 分支，条件分支 (CTA_dH == 128)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@73c59c05 第 587 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L587)

## tgv_gqa · `::reduce_op`

<a id="gate-50b4b3f756b8e59b"></a> 当 `条件分支 (Op == ReduceOp::Sum)，前项的 else 分支，条件分支 (Op == ReduceOp::Max)，前项的 else 分支，条件分支 (Op == ReduceOp::Min)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 382 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L382)

<a id="gate-2d207df487c640b0"></a> 当 `条件分支 (Op == ReduceOp::Sum)，前项的 else 分支，条件分支 (Op == ReduceOp::Max)，前项的 else 分支，条件分支 (Op == ReduceOp::Min)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@73c59c05 第 407 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L407)

## tgv_gqa · `::tmem_load`

<a id="gate-de35b678f964f086"></a> `TD` 必须满足寄存器存储条件。 [cutlass@73c59c05 第 525 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L525)

<a id="gate-a9d77164a1d93f35"></a> `size(rD)` 必须等于 `Int<RegNumDst>{}`。 [cutlass@73c59c05 第 531 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L531)

## tgv_gqa · `::tmem_store`

<a id="gate-556e5f4530391fad"></a> `TS` 必须满足寄存器存储条件。 [cutlass@73c59c05 第 549 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L549)

<a id="gate-8ba4e89599a450b9"></a> `size(rS)` 必须等于 `Int<RegNumSrc>{}`。 [cutlass@73c59c05 第 555 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L555)

## tgv_gqa_paged · `::gqa_paged_host`

<a id="gate-d7b2e63e4cec3fb7"></a> `((CTA_qHLocal * CTA_qL) % 8)` 必须等于 `0`。 [cutlass@e8ecfad7 第 643 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L643)

<a id="gate-a4bc47baa56dcdc8"></a> `((CTA_qHLocal * CTA_qL) % NumReductionCTA)` 必须等于 `0`。 [cutlass@e8ecfad7 第 634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L634)

<a id="gate-bb1931c4d82b436a"></a> 以下任选一项：（`CTA_dH` 必须等于 `128`）；（`CTA_dH` 必须等于 `64`）。 [cutlass@e8ecfad7 第 645 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L645)

<a id="gate-8c9f41b4bdd08731"></a> `BMM1_DMA_Stage` 最小为 `BMM2_DMA_Stage`。 [cutlass@e8ecfad7 第 764 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L764)

<a id="gate-ce5fa09122478815"></a> `CTA_kvL` 可被 `Page_Size` 整除。 [cutlass@e8ecfad7 第 701 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L701)

<a id="gate-029e7b7bab2833b4"></a> `CTA_kvL` 必须等于 `128`。 [cutlass@e8ecfad7 第 642 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L642)

<a id="gate-c6841e9f463d9d9d"></a> `Num_Page_Idx_Per_Stage` 可被 `NumPagePerCTATile` 整除。 [cutlass@e8ecfad7 第 736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L736)

<a id="gate-e07d4a02bda7481d"></a> `Page_Idx_Stage` 必须等于 `2`。 [cutlass@e8ecfad7 第 741 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L741)

<a id="gate-d476b024d6b63429"></a> `Tiles_Per_Pi_Stage_Host` 最小为 `2`。 [cutlass@e8ecfad7 第 745 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L745)

<a id="gate-b8fa55bf038ebec9"></a> `cosize_v<decltype(sK_paged_layout)>` 必须等于 `cosize_v<decltype(sK_layout)>`。 [cutlass@e8ecfad7 第 717 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L717)

<a id="gate-0732b1d252cc9edd"></a> `cosize_v<decltype(sV_paged_layout)>` 必须等于 `cosize_v<decltype(sV_layout)>`。 [cutlass@e8ecfad7 第 719 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L719)

[返回BLACKWELL primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-077de0d4e)
