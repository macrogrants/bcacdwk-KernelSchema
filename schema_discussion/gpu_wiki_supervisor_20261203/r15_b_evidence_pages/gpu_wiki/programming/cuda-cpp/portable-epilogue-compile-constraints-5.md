# PORTABLE epilogue · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## predicated_tile_iterator_strided_dgrad · `PredicatedTileIteratorStridedDgrad::Params`

<a id="gate-836bdd7e779f6e63"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 209 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L209)

## shared_load_iterator_mixed · `SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 16, 8, true>`

<a id="gate-81a2f703cac3fc08"></a> `sizeof_bits<Element>::value` 必须等于 `32`。 [cute-gemm@37f3a01e 第 266 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L266)

<a id="gate-afafe623caa8ca4c"></a> `sizeof_bits<Element>::value` 必须等于 `32`。 [cutlass@e8ecfad7 第 266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L266)

<a id="gate-1b235f34c0338149"></a> `sizeof_bits<Element>::value` 必须等于 `32`。 [cutlass@f3fde583 第 266 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L266)

## shared_load_iterator_mixed · `SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 8, 8, true>`

<a id="gate-490f8309f7427d8c"></a> `sizeof_bits<Element>::value` 必须等于 `32`。 [cute-gemm@37f3a01e 第 435 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L435)

<a id="gate-1153f8b4b6fddeaf"></a> `sizeof_bits<Element>::value` 必须等于 `32`。 [cutlass@e8ecfad7 第 435 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L435)

<a id="gate-db493b0f9bc321a0"></a> `sizeof_bits<Element>::value` 必须等于 `32`。 [cutlass@f3fde583 第 435 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L435)

## tile_iterator_simt · `TileIteratorSimtDirect2dConv::add_pointer_offset`

<a id="gate-3d4d2af0683f3a1b"></a> `ThreadShape::kColumn` 可被 `MmaSimtPolicy::LaneMmaShape::kN` 整除。 [cute-gemm@37f3a01e 第 437 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L437)

<a id="gate-f5bdffeafb8de689"></a> `ThreadShape::kColumn` 可被 `MmaSimtPolicy::LaneMmaShape::kN` 整除。 [cutlass@e8ecfad7 第 437 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L437)

<a id="gate-7a54b74cdd4c291f"></a> `ThreadShape::kColumn` 可被 `MmaSimtPolicy::LaneMmaShape::kN` 整除。 [cutlass@f3fde583 第 437 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L437)

## tile_iterator_tensor_op_mixed · `TileIteratorTensorOpMixed::Detail`

<a id="gate-8cd7048084d22708"></a> `kPointerCount` 最大为 `4`。 [cute-gemm@37f3a01e 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L111)

<a id="gate-4d92b97fa5a4a80c"></a> `kPointerCount` 最大为 `kMaxPointerCount`。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L114)

<a id="gate-9a12b16e4e3090e3"></a> `kPointerCount` 最大为 `kMaxPointerCount`。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L114)

<a id="gate-66b9b5a7477e14cb"></a> `Element 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 112 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L112)

<a id="gate-f3401483bb5de840"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L115)

<a id="gate-d807240cfd7546e9"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L115)

## tile_iterator_tensor_op_mixed · `TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, float, 32, 8, 16, 8>::Detail`

<a id="gate-a12676f500601e73"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 750 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L750)

<a id="gate-1ec975d4bf512e5f"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 750 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L750)

## tile_iterator_tensor_op_mixed · `TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, float, 32, 8, 8, 8>::Detail`

<a id="gate-bac06aa072f4f129"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 942 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L942)

<a id="gate-9ce0776e71ca9af4"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 942 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L942)

## tile_iterator_tensor_op_mixed · `TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 16, 8, true>::Detail`

<a id="gate-f1635c293ca12c2b"></a> `Element 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 366 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L366)

<a id="gate-3f047b12e1b809b8"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 360 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L360)

<a id="gate-9fa32e7a3647124e"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 360 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L360)

## tile_iterator_tensor_op_mixed · `TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 8, 8, true>::Detail`

<a id="gate-bfff388be4ddd3e3"></a> `Element 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 570 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L570)

<a id="gate-99a5d68e50010b8c"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 558 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L558)

<a id="gate-735d271467b6e727"></a> `Element 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 558 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L558)

## visitor_2x · `OutputTileThreadLayout`

<a id="gate-2a8f6b52ade783a9"></a> `Stages_` 最大为 `2`。 [cute-gemm@37f3a01e 第 356 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L356)

<a id="gate-acb228f59fcf51e8"></a> `Stages_` 最大为 `2`。 [cutlass@e8ecfad7 第 356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L356)

<a id="gate-0898df7ccebdc5e3"></a> `Stages_` 最大为 `2`。 [cutlass@f3fde583 第 356 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L356)

## visitor_2x · `TopologicalVisitor2x`

<a id="gate-149b41e330916d05"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [cute-gemm@37f3a01e 第 235 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L235)

<a id="gate-3ca4e44d91c0417e"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [cutlass@e8ecfad7 第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L235)

<a id="gate-9d051ab5c68b760f"></a> `rank(EdgeTuple{})` 必须等于 `sizeof...(Ops)`。 [cutlass@f3fde583 第 235 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L235)

<a id="gate-290c264444077128"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 234 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L234)

<a id="gate-e67445a4bd6e1315"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L234)

<a id="gate-51c332de67b1593f"></a> `EdgeTuple` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 234 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L234)

<a id="gate-9f18bac94d726e57"></a> `sizeof...(Ops)` 必须大于 `1`。 [cute-gemm@37f3a01e 第 236 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L236)

<a id="gate-3fb2fe5c35992979"></a> `sizeof...(Ops)` 必须大于 `1`。 [cutlass@e8ecfad7 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L236)

<a id="gate-164b4fbc42bc65db"></a> `sizeof...(Ops)` 必须大于 `1`。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L236)

## visitor_load · `VisitorScalarBroadcast`

<a id="gate-bad826f1d0aeabe9"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0,_0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,_1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 95 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L95)

<a id="gate-b273f1646a0706cc"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0,_0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,_1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L95)

<a id="gate-f650b568b4dc6f8e"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0,_0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,_1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L95)

<a id="gate-62998758cad16318"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0,_0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,_1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 95 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L95)

## visitor_store · `VisitorScalarReduction`

<a id="gate-60d0096b84b27c1e"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0, _1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 656 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L656)

<a id="gate-3e04f39c942a995f"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0, _1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 671 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L671)

<a id="gate-aee90384cedfffd1"></a> 以下任选一项：（`StrideMNL`、`Stride<_0,_0, _0>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0, _1>` 必须满足“类型相同”）；（`StrideMNL`、`Stride<_0,_0,int>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 671 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L671)

[返回PORTABLE epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
