# SM120 epilogue · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-e75d04b734d4d3f"></a> `::copy_with_bounds_check`。排除以下情形（（`Clear_OOB_MN` 必须为真）且（排除以下情形（`Clear_OOB_K` 必须为真）））。 [原特化第 46 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L46)

<a id="pred-63643dd9b2857db"></a> `OutputWriter::copy_with_predicate`。排除以下情形（（`Clear_OOB_MN` 必须为真）且（排除以下情形（`Clear_OOB_K` 必须为真）））。 [原特化第 168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L168)

<a id="pred-0ea90f5d86a5d6b"></a> `Sm120BlockScaleFactorColStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<0>(EpilogueTile{}) && ((size<0>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 855 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L855)

<a id="pred-bafffd7b2971935"></a> `Sm120BlockScaleFactorColStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<0>(EpilogueTile{}) && ((size<0>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 855 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L855)

<a id="pred-b6c932e521a0fa1"></a> `Sm120BlockScaleFactorColStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<0>(EpilogueTile{}) && ((size<0>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 855 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L855)

<a id="pred-38a44f0bffe101c"></a> `Sm120BlockScaleFactorRowStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 476 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L476)

<a id="pred-fa1bf95cb87f3c3"></a> `Sm120BlockScaleFactorRowStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 476 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L476)

<a id="pred-6ec898c47e91bcd"></a> `Sm120BlockScaleFactorRowStore::get_consumer_store_callbacks`。此特化执行编译期谓词 `size<1>(EpilogueTile{}) && ((size<1>(EpilogueTile{}) & (size<1>(EpilogueTile{}) - 1)) == 0)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 476 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L476)

[返回SM120 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-51fd5f3fe)
