# SM100 epilogue · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-536601a2ae91c42"></a> `sm100_builder`。排除以下情形（（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）且（排除以下情形（要求默认融合算子；实际模板参数 `FusionOp`）））。 [原特化第 1742 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1742)

<a id="pred-f318e1e7135aa5d"></a> `sm100_builder`。排除以下情形（（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）且（排除以下情形（要求默认融合算子；实际模板参数 `FusionOp`）））。 [原特化第 1741 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1741)

<a id="pred-bd60dddb7016cd0"></a> `sm100_builder`。排除以下情形（（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）且（排除以下情形（要求默认融合算子；实际模板参数 `FusionOp`）））。 [原特化第 1742 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1742)

<a id="pred-ef4b11b28264d75"></a> `sm100_builder`。排除以下情形（（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）且（排除以下情形（要求默认融合算子；实际模板参数 `FusionOp`）））。 [原特化第 1796 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1796)

<a id="pred-2cc97ac20eb02d5"></a> `sm100_builder`。排除以下情形（（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）且（排除以下情形（要求默认融合算子；实际模板参数 `FusionOp`）））。 [原特化第 1775 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1775)

<a id="pred-32a96f1a6469b82"></a> `sm100_builder`。排除以下情形（（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）且（排除以下情形（要求默认融合算子；实际模板参数 `FusionOp`）））。 [原特化第 1775 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1775)

<a id="pred-3237332eec98866"></a> `sm100_epilogue_array_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L172)

<a id="pred-4076f53debda1f7"></a> `sm100_epilogue_array_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 165 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L165)

<a id="pred-8948a4cbf2b812d"></a> `sm100_epilogue_array_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L172)

<a id="pred-e3ae1c1ecdfd010"></a> `sm100_epilogue_array_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L168)

<a id="pred-034e9f96b4d4fcd"></a> `sm100_epilogue_array_planar_complex_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L159)

<a id="pred-09d7df1c98bc4af"></a> `sm100_epilogue_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L168)

<a id="pred-4086c1ce8250b0d"></a> `sm100_epilogue_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 168 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L168)

<a id="pred-bb18eda91996e31"></a> `sm100_epilogue_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L168)

<a id="pred-ab3bbe585bd7cc5"></a> `sm100_epilogue_array_planar_complex_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L157)

<a id="pred-2c724c30dd2e610"></a> `sm100_epilogue_array_planar_complex_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 157 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L157)

<a id="pred-90418857f98e727"></a> `sm100_epilogue_array_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 172 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L172)

<a id="pred-15c47fc82ce7984"></a> `sm100_epilogue_array_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L172)

<a id="pred-1e8ec5d529361e2"></a> `sm100_epilogue_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 169 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L169)

<a id="pred-6a1140863dd5cd2"></a> `sm100_epilogue_array_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L172)

<a id="pred-8e9335695662e62"></a> `sm100_epilogue_planar_complex_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 150 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L150)

<a id="pred-56e70707b07d7b8"></a> `sm100_epilogue_planar_complex_tma_warpspecialized`。排除以下情形（（`ReuseSmemC` 必须为真）且（排除以下情形（`support_smem_reuse` 必须为真）））。 [原特化第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L150)

<a id="pred-cd3286dc2097438"></a> `sm100_builder`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1445 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1445)

<a id="pred-049563aaceedede"></a> `sm100_builder`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1444 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1444)

<a id="pred-277e42e4e533358"></a> `sm100_builder`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 743 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L743)

<a id="pred-e405cbce10995b9"></a> `sm100_builder`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1445 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1445)

<a id="pred-7865dc80800bd3b"></a> `sm100_builder`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1493 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1493)

<a id="pred-a90dda9440df16d"></a> `sm100_builder`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1472 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1472)

<a id="pred-96adde102534ac2"></a> `sm100_builder`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1472 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1472)

<a id="pred-7fd24a0fbeba867"></a> `::fusion_callbacks`。前项的 else 分支 生效时，要求默认融合算子；实际模板参数 `FusionOp`。 [原特化第 1567 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1567)

<a id="pred-95c4a9fbdef1531"></a> `::fusion_callbacks`。前项的 else 分支 生效时，要求默认融合算子；实际模板参数 `FusionOp`。 [原特化第 1546 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1546)

<a id="pred-44c13fe9a62dbde"></a> `::fusion_callbacks`。前项的 else 分支 生效时，要求默认融合算子；实际模板参数 `FusionOp`。 [原特化第 1546 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1546)

<a id="pred-c8aae020bcc889b"></a> `Sm100BlockScaleFactorColStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 622 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L622)

<a id="pred-bd4690bd4d66515"></a> `Sm100BlockScaleFactorColStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 622 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L622)

<a id="pred-b41e887c21381f5"></a> `Sm100BlockScaleFactorColStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 622 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L622)

<a id="pred-c6d2d7478b7894d"></a> `Sm100BlockScaleFactorRowStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 297 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L297)

<a id="pred-7f65c134aa0702b"></a> `Sm100BlockScaleFactorRowStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 300 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L300)

<a id="pred-73f3b26fdfeb20b"></a> `Sm100BlockScaleFactorRowStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 300 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L300)

<a id="pred-c6a108ae2be6c7d"></a> `Sm100BlockScaleFactorRowStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 300 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L300)

<a id="pred-2404d0799c6e912"></a> `Sm100FmhaFwdEpilogueTmaWarpspecialized::to_underlying_arguments`。采用变长表示；实际模板参数 `tuple_element_t<0, ProblemShape>`。 [原特化第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L94)

<a id="pred-d7fde3ec880df5f"></a> `Sm100TmaBuilderImpl`。编译期类型判定 `is_aligned` 必须对 `ElementC_, AlignmentC, ElementD_, AlignmentD` 成立。 [原特化第 1159 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1159)

<a id="pred-ac5bfdd8c2c8c1c"></a> `Sm100TmaBuilderImpl`。编译期类型判定 `is_aligned` 必须对 `ElementC_, AlignmentC, ElementD_, AlignmentD` 成立。 [原特化第 1158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1158)

<a id="pred-d4f10ae741e79f1"></a> `Sm100TmaBuilderImpl`。编译期类型判定 `is_aligned` 必须对 `ElementC_, AlignmentC, ElementD_, AlignmentD` 成立。 [原特化第 1159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1159)

<a id="pred-4bb767c3767263f"></a> `Sm100TmaBuilderImpl`。编译期类型判定 `is_aligned` 必须对 `ElementC_, AlignmentC, ElementD_, AlignmentD` 成立。 [原特化第 1176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1176)

<a id="pred-d7bf963b173bab9"></a> `Sm100TmaBuilderImpl`。编译期类型判定 `is_aligned` 必须对 `ElementC_, AlignmentC, ElementD_, AlignmentD` 成立。 [原特化第 1176 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1176)

<a id="pred-73ff5fff058b28f"></a> `Sm100TmaBuilderImpl`。编译期类型判定 `is_aligned` 必须对 `ElementC_, AlignmentC, ElementD_, AlignmentD` 成立。 [原特化第 1176 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1176)

<a id="pred-131d162d452b2c7"></a> `Sm100TmaBuilderImpl`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1156 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1156)

<a id="pred-7d910524eb22a17"></a> `Sm100TmaBuilderImpl`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1155)

<a id="pred-3df180dfaa8a8b0"></a> `Sm100TmaBuilderImpl`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 467 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L467)

<a id="pred-2b26468c566dc37"></a> `Sm100TmaBuilderImpl`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1156 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1156)

<a id="pred-3a8f82fdf4113f0"></a> `Sm100TmaBuilderImpl`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1173)

<a id="pred-8ce4ce1ab0aa3c3"></a> `Sm100TmaBuilderImpl`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1173 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1173)

<a id="pred-b78cfcea2978f26"></a> `Sm100TmaBuilderImpl`。（`Is1SmMma` 必须为真）与此项恰有一项成立：（`Is2SmMma` 必须为真）。 [原特化第 1173 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1173)

<a id="pred-30753293d0dc08a"></a> `Sm100TmaBuilderImpl::fusion_callbacks`。要求默认融合算子；实际模板参数 `FusionOp`。 [原特化第 1280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1280)

<a id="pred-2ab72096f1f7c36"></a> `Sm100TmaBuilderImpl::fusion_callbacks`。要求默认融合算子；实际模板参数 `FusionOp`。 [原特化第 1259 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1259)

<a id="pred-a75a14588516c81"></a> `Sm100TmaBuilderImpl::fusion_callbacks`。要求默认融合算子；实际模板参数 `FusionOp`。 [原特化第 1259 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1259)

[返回SM100 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-b41b573db)
