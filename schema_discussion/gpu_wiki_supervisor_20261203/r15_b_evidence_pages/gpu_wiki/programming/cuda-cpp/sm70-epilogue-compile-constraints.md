# SM70 epilogue · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm70_epilogue_vectorized · `::operator()`

<a id="gate-a74271501f6883ea"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 292 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L292)

<a id="gate-fa6573e2b7663f4f"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 292 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L292)

<a id="gate-a0e69ab5c6a2cabb"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 292 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L292)

<a id="gate-1262c84a8455012a"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L291)

<a id="gate-563d3485fea7d5e5"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 291 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L291)

<a id="gate-93c7c602ce79e550"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@df18f5e4 第 291 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L291)

<a id="gate-12c4277ac439637d"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L289)

<a id="gate-082a45bc638f62c5"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 289 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L289)

<a id="gate-d0121284614001ff"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 289 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L289)

<a id="gate-8f3def493ef5eb4b"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 290 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L290)

<a id="gate-e6009d6efa46431e"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 290 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L290)

<a id="gate-7ce914fe648a3aba"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 290 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L290)

## sm70_epilogue_vectorized · `Epilogue`

<a id="gate-67f24105b2b50a60"></a> 以下任选一项：（`EpilogueScheduleType`、`EpilogueSimtVectorized` 必须满足“类型相同”）；（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L61)

<a id="gate-e9db8295f78be8b6"></a> 以下任选一项：（`EpilogueScheduleType`、`EpilogueSimtVectorized` 必须满足“类型相同”）；（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L61)

<a id="gate-9ce8c40756beea52"></a> 以下任选一项：（`EpilogueScheduleType`、`EpilogueSimtVectorized` 必须满足“类型相同”）；（`EpilogueScheduleType`、`EpiloguePtrArraySimtVectorized` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 61 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L61)

<a id="gate-5bbaa3540fea0b53"></a> `rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 91 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L91)

<a id="gate-a651414de296a7e5"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L125)

<a id="gate-7668d36c7cb3bb74"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L125)

<a id="gate-c770caa5a63a0c7c"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L125)

<a id="gate-46b50dea55050f27"></a> `rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 92 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L92)

<a id="gate-ce22af27a3ec9333"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L126)

<a id="gate-2ed3ba21b6a8bef8"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L126)

<a id="gate-20562e649338f699"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 126 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L126)

## sm70_epilogue_vectorized · `Epilogue::operator()`

<a id="gate-4a92c661a704d06f"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 179 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L179)

<a id="gate-a9b726e554fcc8bd"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 178 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L178)

<a id="gate-a55b8e071206a14a"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L176)

<a id="gate-62d9b59a5ae91c07"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 177 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L177)

## sm70_epilogue_vectorized_array · `::operator()`

<a id="gate-369cf1ef66740a3b"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L198)

<a id="gate-a74d5aa3387137f5"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L198)

<a id="gate-f941126682f0378a"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L197)

<a id="gate-5ee07c248347f03e"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L197)

<a id="gate-c54295dfd76bcf52"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L195)

<a id="gate-8a1bd4fe2d041fd0"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L195)

<a id="gate-a0b842629068fcc8"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L196)

<a id="gate-d3ee0d171a458bf6"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L196)

## sm70_epilogue_vectorized_array · `Epilogue`

<a id="gate-8e6b6470b6114ec6"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L107)

<a id="gate-45e086141294c2ce"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L107)

<a id="gate-596efba80df36d08"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L108)

<a id="gate-8086200ef47c89a1"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L108)

[返回SM70 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8ccaedf44)
