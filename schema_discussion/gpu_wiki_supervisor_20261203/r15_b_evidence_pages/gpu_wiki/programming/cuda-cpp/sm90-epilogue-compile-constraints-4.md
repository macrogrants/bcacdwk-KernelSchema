# SM90 epilogue · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_visitor_store_tma_warpspecialized · `Sm90ScalarReduction`

<a id="gate-09acd603897449ac"></a> `decltype(take<0,2>(StrideMNL{}))` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 486 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L486)

<a id="gate-03fa935cfa7146f8"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@e8ecfad7 第 896 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L896)

<a id="gate-8173bedefef4a19b"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [hpc-ops@383b07ad 第 483 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L483)

<a id="gate-43eb3320bca08608"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@f3fde583 第 483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L483)

<a id="gate-dd64a204ae7efc2d"></a> `take<0,2>(StrideMNL{})` 必须等于 `Stride<_0,_0>{}`。 [cutlass@df18f5e4 第 487 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L487)

## sm90_visitor_tma_warpspecialized · `ProducerLoadArgs::Sm90TopologicalVisitor`

<a id="gate-bafda2567d0c3bed"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [cute-gemm@37f3a01e 第 629 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L629)

<a id="gate-657678f03c442c52"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [cutlass@e8ecfad7 第 821 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L821)

<a id="gate-15c0494306f69ec1"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [hpc-ops@383b07ad 第 683 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L683)

<a id="gate-d38b6c1d65a42a8f"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [cutlass@f3fde583 第 683 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L683)

<a id="gate-14b358576da7ecb4"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [cutlass@df18f5e4 第 682 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L682)

<a id="gate-c7f7706d0b4b816a"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 628 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L628)

<a id="gate-4c45a09e69d8b04e"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 820 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L820)

<a id="gate-000789b43010b847"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 682 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L682)

<a id="gate-30893f0829a44d8d"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 682 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L682)

<a id="gate-7f59bd3fafa0c1f6"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 681 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L681)

<a id="gate-d4a5b46d4f11a7a5"></a> `sizeof...(Ops)` 必须大于 `1`。 [cute-gemm@37f3a01e 第 630 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L630)

<a id="gate-ffdeb143449e5285"></a> `sizeof...(Ops)` 必须大于 `1`。 [cutlass@e8ecfad7 第 822 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L822)

<a id="gate-41e1a3dedfb5d923"></a> `sizeof...(Ops)` 必须大于 `1`。 [hpc-ops@383b07ad 第 684 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L684)

<a id="gate-d46cbd4a32e1a2ab"></a> `sizeof...(Ops)` 必须大于 `1`。 [cutlass@f3fde583 第 684 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L684)

<a id="gate-46ceae1c0d4e8ded"></a> `sizeof...(Ops)` 必须大于 `1`。 [cutlass@df18f5e4 第 683 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L683)

## sm90_visitor_topk_softmax · `Sm90TopKSoftmaxColReduction`

<a id="gate-86e96e81ac954043"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@e8ecfad7 第 341 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L341)

<a id="gate-080347006b501d29"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@f3fde583 第 341 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L341)

<a id="gate-843b408cd4e84d39"></a> `Alignment * sizeof_bits_v<ElementOutput>` 可被 `128` 整除。 [cutlass@df18f5e4 第 341 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L341)

<a id="gate-78d2443818e7f278"></a> 以下任选一项：（`TopK` 必须等于 `2`）；（`TopK` 必须等于 `4`）。 [cutlass@e8ecfad7 第 338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L338)

<a id="gate-b00f2761a791ac2d"></a> 以下任选一项：（`TopK` 必须等于 `2`）；（`TopK` 必须等于 `4`）。 [cutlass@f3fde583 第 338 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L338)

<a id="gate-1079805f56d97565"></a> 以下任选一项：（`TopK` 必须等于 `2`）；（`TopK` 必须等于 `4`）。 [cutlass@df18f5e4 第 338 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L338)

<a id="gate-35a93e6f5c722b93"></a> `ElementCompute`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L337)

<a id="gate-29feb5343614b0dd"></a> `ElementCompute`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 337 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L337)

<a id="gate-c1056590eac7f48c"></a> `ElementCompute`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 337 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L337)

## sm90_visitor_topk_softmax · `Sm90TopKSoftmaxColReduction::ReductionResult::shuffle_up_sync`

<a id="gate-19a4cbc9f92f7580"></a> `ReductionResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@e8ecfad7 第 379 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L379)

<a id="gate-8afbc8629947b52e"></a> `ReductionResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@f3fde583 第 379 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L379)

<a id="gate-fe8fbbb430c317e6"></a> `ReductionResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@df18f5e4 第 379 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L379)

## sm90_visitor_topk_softmax · `Sm90TopKSoftmaxColReduction::TopKResult::shuffle_down_sync`

<a id="gate-a9cafe33c8a6c582"></a> 当 `条件分支 (TopK == 2)，前项的 else 分支，条件分支 (TopK == 4)` 生效时，`TopKResult 的字节数` 必须等于 `2 * uint64_t 的字节数`。 [cutlass@e8ecfad7 第 444 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L444)

<a id="gate-d8a1ec5c203133ca"></a> 当 `条件分支 (TopK == 2)，前项的 else 分支，条件分支 (TopK == 4)` 生效时，`TopKResult 的字节数` 必须等于 `2 * uint64_t 的字节数`。 [cutlass@f3fde583 第 444 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L444)

<a id="gate-dade4b97b6e8ee2d"></a> 当 `条件分支 (TopK == 2)，前项的 else 分支，条件分支 (TopK == 4)` 生效时，`TopKResult 的字节数` 必须等于 `2 * uint64_t 的字节数`。 [cutlass@df18f5e4 第 444 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L444)

<a id="gate-613d03b7079852d3"></a> 当 `条件分支 (TopK == 2)` 生效时，`TopKResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@e8ecfad7 第 437 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L437)

<a id="gate-0e6624992ef8a590"></a> 当 `条件分支 (TopK == 2)` 生效时，`TopKResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@f3fde583 第 437 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L437)

<a id="gate-86b297ddd945a97e"></a> 当 `条件分支 (TopK == 2)` 生效时，`TopKResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@df18f5e4 第 437 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L437)

## sm90_visitor_topk_softmax · `Sm90TopKSoftmaxColReduction::TopKResult::shuffle_xor_sync`

<a id="gate-c5332681c0ebddf9"></a> 当 `条件分支 (TopK == 2)，前项的 else 分支，条件分支 (TopK == 4)` 生效时，`TopKResult 的字节数` 必须等于 `2 * uint64_t 的字节数`。 [cutlass@e8ecfad7 第 413 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L413)

<a id="gate-ed14c6a94dbe200b"></a> 当 `条件分支 (TopK == 2)，前项的 else 分支，条件分支 (TopK == 4)` 生效时，`TopKResult 的字节数` 必须等于 `2 * uint64_t 的字节数`。 [cutlass@f3fde583 第 413 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L413)

<a id="gate-1a721439a4591a25"></a> 当 `条件分支 (TopK == 2)，前项的 else 分支，条件分支 (TopK == 4)` 生效时，`TopKResult 的字节数` 必须等于 `2 * uint64_t 的字节数`。 [cutlass@df18f5e4 第 413 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L413)

<a id="gate-75ebb948b40aa136"></a> 当 `条件分支 (TopK == 2)` 生效时，`TopKResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@e8ecfad7 第 406 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L406)

<a id="gate-331e50056b055476"></a> 当 `条件分支 (TopK == 2)` 生效时，`TopKResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@f3fde583 第 406 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L406)

<a id="gate-f89f3016bc43cfbe"></a> 当 `条件分支 (TopK == 2)` 生效时，`TopKResult 的字节数` 必须等于 `uint64_t 的字节数`。 [cutlass@df18f5e4 第 406 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L406)

## sm90_visitor_topk_softmax · `Sm90TopKSoftmaxColReduction::get_consumer_store_callbacks`

<a id="gate-9849ce67967ca4ff"></a> `decltype(warp_layout_MN 的 mode 1 长度)::value` 最大为 `1`。 [cutlass@e8ecfad7 第 713 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L713)

<a id="gate-964383f55782b301"></a> `decltype(warp_layout_MN 的 mode 1 长度)::value` 最大为 `1`。 [cutlass@f3fde583 第 713 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L713)

<a id="gate-b8265d2cb789a755"></a> `decltype(warp_layout_MN 的 mode 1 长度)::value` 最大为 `1`。 [cutlass@df18f5e4 第 712 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L712)

[返回SM90 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
