# PORTABLE epilogue · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## callbacks · `FusionCallbacks`

<a id="gate-deabcfbf000117db"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 55 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/callbacks.hpp#L55)

<a id="gate-99e948d33e847016"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/callbacks.hpp#L55)

<a id="gate-8177932a469a8711"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/callbacks.hpp#L55)

## collective_builder · `CollectiveBuilder`

<a id="gate-57922a0e29977f22"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 69 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/collective_builder.hpp#L69)

<a id="gate-2191b6a3ea610376"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/collective_builder.hpp#L71)

<a id="gate-884679faf8b9d744"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/collective_builder.hpp#L71)

<a id="gate-e195dc707362eda9"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 71 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/collective_builder.hpp#L71)

## default_epilogue · `DefaultEpilogue`

<a id="gate-0af6f70e774fd16d"></a> `rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 85 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L85)

<a id="gate-7bb7cef82502242d"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L90)

<a id="gate-66d6d4b9ed364dd2"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L90)

<a id="gate-792843a78cbea62c"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 89 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L89)

<a id="gate-1b6f5859ba475a28"></a> `rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 86 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L86)

<a id="gate-370ecd4b88ace884"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L91)

<a id="gate-36623a9eb99e216c"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L91)

<a id="gate-6790a650cb0a9b2e"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 90 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L90)

## default_epilogue · `DefaultEpilogue::operator()`

<a id="gate-0613d087339df60e"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 171 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L171)

<a id="gate-23b2b81b3730a081"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L179)

<a id="gate-b171aaf496531988"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L179)

<a id="gate-a1d944b6ce705252"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 178 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L178)

<a id="gate-9a793a674dcd2119"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 170 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L170)

<a id="gate-46bba8b1a21c50c7"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L178)

<a id="gate-339aff6ad1ac4ddb"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L178)

<a id="gate-102cbcc74d602af7"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@df18f5e4 第 177 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L177)

<a id="gate-da702e274fd75b83"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 168 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L168)

<a id="gate-d93bfd94f5f2a91d"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L176)

<a id="gate-c28d04e5048484a3"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L176)

<a id="gate-e81cedac5c49bc3f"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 175 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L175)

<a id="gate-b8807e17fce74337"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 169 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L169)

<a id="gate-89f708d6b5f84069"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L177)

<a id="gate-27d2fbc2de3752e3"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L177)

<a id="gate-37234319777447d1"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 176 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L176)

<a id="gate-dc2114dad921e859"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 197 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L197)

<a id="gate-5e70a38999facc74"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L205)

<a id="gate-ca4612f8bf76a61f"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L205)

<a id="gate-34f880fe8298679f"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 204 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L204)

<a id="gate-786ecc88d16bfdf9"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cute-gemm@37f3a01e 第 198 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L198)

<a id="gate-f370c20eca01c538"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L206)

<a id="gate-f6e24bfa09f6edf8"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L206)

<a id="gate-0c93a1611ca99d42"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cutlass@df18f5e4 第 205 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L205)

<a id="gate-682bb6a8ff0c9c6f"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cute-gemm@37f3a01e 第 200 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L200)

<a id="gate-62d1e6cd1b2a06a2"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L208)

<a id="gate-619beb62a7061c8a"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L208)

<a id="gate-247618322e7a542e"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L207)

## default_epilogue_array · `DefaultEpilogueArray`

<a id="gate-efbdedd037aa788b"></a> 以下任选一项：（`EpilogueSchedule`、`PtrArrayNoSmemWarpSpecialized` 必须满足“类型相同”）；（`EpilogueSchedule`、`PtrArrayDefault` 必须满足“类型相同”）；（`EpilogueSchedule`、`PtrArrayNoSmemWarpSpecializedTransposed` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L92)

<a id="gate-23e18d75d5514fbf"></a> 以下任选一项：（`EpilogueSchedule`、`PtrArrayNoSmemWarpSpecialized` 必须满足“类型相同”）；（`EpilogueSchedule`、`PtrArrayDefault` 必须满足“类型相同”）；（`EpilogueSchedule`、`PtrArrayNoSmemWarpSpecializedTransposed` 必须满足“类型相同”）。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L92)

<a id="gate-ac1dad9f2b08fb84"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L93)

<a id="gate-ef9e4b4165ed579a"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L93)

<a id="gate-fc4572ebfed9cc34"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L94)

<a id="gate-b20f05e12b5b56a2"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L94)

## default_epilogue_array · `DefaultEpilogueArray::operator()`

<a id="gate-d21e57cce74c851c"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L180)

<a id="gate-38aa63959557b1b4"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L180)

<a id="gate-4fa2218825d31e07"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L246)

<a id="gate-a1772e79cfb50454"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L246)

<a id="gate-6ddecc25d60cfb6d"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L182)

<a id="gate-47653340c3f6d276"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L182)

<a id="gate-2611e5a39ae874c5"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L181)

<a id="gate-b6b2a8027240dd3e"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 181 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L181)

<a id="gate-7e740e1f1696263f"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L179)

<a id="gate-a3e95e0f1b92f750"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L179)

<a id="gate-f161e149dd26ac54"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cutlass@e8ecfad7 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L247)

<a id="gate-7a12121b268254a4"></a> `size(tCgC)` 必须等于 `size(tCgD)`。 [cutlass@f3fde583 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L247)

<a id="gate-a7faaee16241f1d4"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@e8ecfad7 第 249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L249)

<a id="gate-398f23095ccde27c"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@f3fde583 第 249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L249)

## default_epilogue_tensor_op · `DefaultIteratorsTensorOp`

<a id="gate-8d29f6b0469ea1f8"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）；（`ElementsPerAccess` 必须等于 `4`）。 [cutlass@e8ecfad7 第 329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L329)

<a id="gate-dd6fa83900dd0f34"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）；（`ElementsPerAccess` 必须等于 `4`）。 [cutlass@e8ecfad7 第 396 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L396)

<a id="gate-a91d6494327711e3"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）；（`ElementsPerAccess` 必须等于 `4`）。 [cutlass@e8ecfad7 第 463 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L463)

<a id="gate-0de569c18d6c661e"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）；（`ElementsPerAccess` 必须等于 `4`）。 [cutlass@f3fde583 第 329 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L329)

<a id="gate-406b732eb989d237"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）；（`ElementsPerAccess` 必须等于 `4`）。 [cutlass@f3fde583 第 396 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L396)

<a id="gate-9adbeb6fd14fccdb"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）；（`ElementsPerAccess` 必须等于 `4`）。 [cutlass@f3fde583 第 463 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L463)

<a id="gate-d0daeb4c3365c9ff"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）。 [cute-gemm@37f3a01e 第 290 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L290)

<a id="gate-987d138476933b05"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）。 [cute-gemm@37f3a01e 第 357 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L357)

<a id="gate-62f44f47465ba83d"></a> 以下任选一项：（`ElementsPerAccess` 必须等于 `16`）；（`ElementsPerAccess` 必须等于 `8`）。 [cute-gemm@37f3a01e 第 424 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L424)

<a id="gate-e13d37038fd1bf4c"></a> 以下任选一项：（`ElementOutput`、`cutlass::int4b_t` 必须满足“类型相同”）；（`ElementOutput`、`cutlass::uint4b_t` 必须满足“类型相同”）；（`ElementOutput`、`int8_t` 必须满足“类型相同”）；（`ElementOutput`、`uint8_t` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 284 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L284)

<a id="gate-5df3f17c5c9469ac"></a> 以下任选一项：（`ElementOutput`、`cutlass::int4b_t` 必须满足“类型相同”）；（`ElementOutput`、`cutlass::uint4b_t` 必须满足“类型相同”）；（`ElementOutput`、`int8_t` 必须满足“类型相同”）；（`ElementOutput`、`uint8_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 323 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L323)

<a id="gate-d63f97085ac243f3"></a> 以下任选一项：（`ElementOutput`、`cutlass::int4b_t` 必须满足“类型相同”）；（`ElementOutput`、`cutlass::uint4b_t` 必须满足“类型相同”）；（`ElementOutput`、`int8_t` 必须满足“类型相同”）；（`ElementOutput`、`uint8_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 323 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L323)

## default_epilogue_volta_tensor_op · `DefaultEpilogueVoltaTensorOp`

<a id="gate-8eebf9df432ca4be"></a> `kSharedMemAlignment` 必须等于 `8`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L137)

<a id="gate-694929efc02c7e0f"></a> `kSharedMemAlignment` 必须等于 `8`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L137)

<a id="gate-54489e27222d166a"></a> `kSharedMemAlignment` 必须等于 `8`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L137)

## default_epilogue_volta_tensor_op · `DefaultEpilogueVoltaTensorOpAffineRankN`

<a id="gate-d042a67b3873f7e2"></a> `kSharedMemAlignment` 必须等于 `8`。 [cute-gemm@37f3a01e 第 305 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L305)

<a id="gate-f48981a0ee655ae8"></a> `kSharedMemAlignment` 必须等于 `8`。 [cutlass@e8ecfad7 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L305)

<a id="gate-c7b18bf2ea9ed33a"></a> `kSharedMemAlignment` 必须等于 `8`。 [cutlass@f3fde583 第 305 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L305)

## default_epilogue_volta_tensor_op · `DefaultEpilogueVoltaTensorOpStridedDgrad`

<a id="gate-69f2323c9865cd06"></a> `kSharedMemAlignment` 必须等于 `8`。 [cute-gemm@37f3a01e 第 220 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L220)

<a id="gate-a1998e8480094e60"></a> `kSharedMemAlignment` 必须等于 `8`。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L220)

<a id="gate-646034f2ae07723c"></a> `kSharedMemAlignment` 必须等于 `8`。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L220)

## default_thread_map_simt · `DefaultThreadMapSimt::Detail`

<a id="gate-c83c1dd2aba77877"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 75 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_simt.h#L75)

<a id="gate-f6fc56683db9103b"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_simt.h#L75)

<a id="gate-c927c90a25b7c914"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_simt.h#L75)

## default_thread_map_tensor_op · `DefaultInterleavedConvThreadMapTensorOp::Detail`

<a id="gate-0d413bde78802251"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L176)

<a id="gate-a72cbcc397b0cd75"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L176)

<a id="gate-5ce8e34fe70b5a1f"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L176)

## default_thread_map_tensor_op · `DefaultInterleavedThreadMapTensorOp::Detail`

<a id="gate-e0ff5815ab7dbd33"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 127 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L127)

<a id="gate-0ca1ce9bb5de2762"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L127)

<a id="gate-ca8519036db29115"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L127)

## default_thread_map_tensor_op · `DefaultThreadMapTensorOp::Detail`

<a id="gate-565028440756831a"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 76 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L76)

<a id="gate-c071c887ae57434d"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L76)

<a id="gate-c43fb5b5a0aa4b97"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L76)

## default_thread_map_tensor_op_for_fused_bias · `DefaultThreadMapTensorOpForFusedBias::Detail`

<a id="gate-cfb6e815826b5955"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [cutlass@e8ecfad7 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_thread_map_tensor_op_for_fused_bias.h#L77)

<a id="gate-7161da2a66e10da5"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）。 [cutlass@f3fde583 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_thread_map_tensor_op_for_fused_bias.h#L77)

## default_thread_map_volta_tensor_op · `Detail`

<a id="gate-48095c2119c9070c"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 95 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L95)

<a id="gate-c2341a9bac7771d7"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L176)

<a id="gate-45f40cdded2a4c71"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L95)

<a id="gate-50020cb1defc0f17"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L176)

<a id="gate-7db04b4878370efe"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L95)

<a id="gate-2770cf8e8621e287"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L176)

## default_thread_map_wmma_tensor_op · `DefaultThreadMapWmmaTensorOp::Detail`

<a id="gate-12228f655113d800"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 78 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_wmma_tensor_op.h#L78)

<a id="gate-7640abbcec78a3ec"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_wmma_tensor_op.h#L78)

<a id="gate-74f4463a14beff16"></a> 同时满足：（`ThreadblockShape::kM` 可被 `WarpShape::kM` 整除）；（`ThreadblockShape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_wmma_tensor_op.h#L78)

## dispatch_policy · `Sm100PtrArrayTmaWarpSpecialized`

<a id="gate-98a444c4de2d8edd"></a> `StagesC` 最小为 `1`。 [cutlass@e8ecfad7 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/dispatch_policy.hpp#L248)

<a id="gate-a26a29c70bb3ac55"></a> `StagesC` 最小为 `1`。 [cutlass@f3fde583 第 241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/dispatch_policy.hpp#L241)

<a id="gate-6af19e1152229117"></a> `StagesC` 最小为 `1`。 [cutlass@147f5673 第 241 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/dispatch_policy.hpp#L241)

[返回PORTABLE epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
