# SM80 collective · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## collective_inverse · `::convert_c_layout_to_a_layout`

<a id="gate-5f5bbd35b2bb1c84"></a> `a_frag_atom_size` 可被 `c_frag_atom_size` 整除。 [cuLA@6cacc37f 第 77 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L77)

## collective_inverse · `::convert_fp32_acc_to_tf32_operandA_layout`

<a id="gate-8c20d004da558922"></a> 以下任选一项：（`RoundingTF32` 必须为假）；（`ElemDst`、`cutlass::tfloat32_t` 必须满足“类型相同”）。 [cuLA@6cacc37f 第 149 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L149)

<a id="gate-26bc88a19890fe87"></a> 以下任选一项：（`RoundingTF32` 必须为真）；（`ElemDst`、`float` 必须满足“类型相同”）。 [cuLA@6cacc37f 第 148 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L148)

<a id="gate-74bc20a07a673926"></a> `ElemSrc`、`float` 必须满足“类型相同”。 [cuLA@6cacc37f 第 147 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L147)

## collective_inverse · `CollectiveInverse`

<a id="gate-d042fbf2a35e6fcb"></a> 以下任选一项：（`Element`、`half` 必须满足“类型相同”）；（`Element`、`cutlass::half_t` 必须满足“类型相同”）。 [cuLA@6cacc37f 第 750 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L750)

## collective_inverse · `CollectiveInverse::blockwise_diagonal_inversed_16x16_to_32x32`

<a id="gate-4c72a7475406d1f1"></a> 以下任选一项：（`is_contiguous<0>(L)` 必须等于 `1`）；（`is_contiguous<1>(L)` 必须等于 `1`）。 [cuLA@6cacc37f 第 956 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L956)

<a id="gate-c451e0c593f05267"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 952 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L952)

<a id="gate-803f5cdf9b90ffca"></a> `L 的 mode 0 长度` 必须等于 `32`。 [cuLA@6cacc37f 第 953 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L953)

<a id="gate-c46f41d671e98ac9"></a> `L 的 mode 1 长度` 必须等于 `32`。 [cuLA@6cacc37f 第 954 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L954)

## collective_inverse · `CollectiveInverse::blockwise_diagonal_inversed_32x32_to_64x64`

<a id="gate-0f9521d4a192bd09"></a> 以下任选一项：（`is_contiguous<0>(L)` 必须等于 `1`）；（`is_contiguous<1>(L)` 必须等于 `1`）。 [cuLA@6cacc37f 第 1039 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1039)

<a id="gate-e1ebe995fdf1931c"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 1035 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1035)

<a id="gate-b40aface40192f4e"></a> `L 的 mode 0 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 1036 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1036)

<a id="gate-4bf80717c1332218"></a> `L 的 mode 1 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 1037 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1037)

## collective_inverse · `CollectiveInverse::blockwise_diagonal_inversed_4x4_to_8x8`

<a id="gate-b8707927c9a1281a"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 855 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L855)

<a id="gate-5f3e5646a7c0130e"></a> `L 的 mode 0 长度` 必须等于 `8`。 [cuLA@6cacc37f 第 856 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L856)

<a id="gate-71d61e1dbadd16ac"></a> `L 的 mode 1 长度` 必须等于 `8`。 [cuLA@6cacc37f 第 857 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L857)

## collective_inverse · `CollectiveInverse::blockwise_diagonal_inversed_8x8_to_16x16`

<a id="gate-e396ec0fc630a0b9"></a> 以下任选一项：（`is_contiguous<0>(L)` 必须等于 `1`）；（`is_contiguous<1>(L)` 必须等于 `1`）。 [cuLA@6cacc37f 第 871 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L871)

<a id="gate-bfeedbf6dab1273e"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 867 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L867)

<a id="gate-1ab4e2fe376ea960"></a> `L 的 mode 0 长度` 必须等于 `16`。 [cuLA@6cacc37f 第 868 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L868)

<a id="gate-22a9f3cc4f26d4e6"></a> `L 的 mode 1 长度` 必须等于 `16`。 [cuLA@6cacc37f 第 869 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L869)

## collective_inverse · `CollectiveInverse::compute`

<a id="gate-6fdea74a97700836"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 759 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L759)

<a id="gate-393b490445cced60"></a> `L 的 mode 0 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 760 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L760)

<a id="gate-9271c6f80534464b"></a> `L 的 mode 1 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 761 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L761)

## collective_inverse · `CollectiveInverse::compute_diagonal_inverse_NxN`

<a id="gate-d2880c27aaa1343e"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 794 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L794)

<a id="gate-7662fd3facce5dd2"></a> `L 的 mode 0 长度` 必须等于 `N`。 [cuLA@6cacc37f 第 795 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L795)

<a id="gate-b9d54cb4b3427157"></a> `L 的 mode 1 长度` 必须等于 `N`。 [cuLA@6cacc37f 第 796 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L796)

## collective_inverse · `CollectiveInverseTF32`

<a id="gate-1e4a93544f1f6ca5"></a> `Element`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cuLA@6cacc37f 第 235 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L235)

## collective_inverse · `CollectiveInverseTF32::blockwise_diagonal_inversed_16x16_to_32x32`

<a id="gate-39f28b2fe13eb182"></a> 以下任选一项：（`is_contiguous<0>(L)` 必须等于 `1`）；（`is_contiguous<1>(L)` 必须等于 `1`）。 [cuLA@6cacc37f 第 480 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L480)

<a id="gate-0988626c05ca5fda"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 476 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L476)

<a id="gate-93530f69fd2a1e55"></a> `L 的 mode 0 长度` 必须等于 `32`。 [cuLA@6cacc37f 第 477 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L477)

<a id="gate-3afdb752037a4d2c"></a> `L 的 mode 1 长度` 必须等于 `32`。 [cuLA@6cacc37f 第 478 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L478)

## collective_inverse · `CollectiveInverseTF32::blockwise_diagonal_inversed_32x32_to_64x64`

<a id="gate-d4529a4f89cd2e66"></a> 以下任选一项：（`is_contiguous<0>(L)` 必须等于 `1`）；（`is_contiguous<1>(L)` 必须等于 `1`）。 [cuLA@6cacc37f 第 602 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L602)

<a id="gate-19046fc97742b11c"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 598 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L598)

<a id="gate-423dc991e3fa4ba8"></a> `L 的 mode 0 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 599 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L599)

<a id="gate-68d8d8b87857b589"></a> `L 的 mode 1 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 600 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L600)

## collective_inverse · `CollectiveInverseTF32::blockwise_diagonal_inversed_8x8_to_16x16`

<a id="gate-9f262c42de8fb842"></a> 以下任选一项：（`is_contiguous<0>(L)` 必须等于 `1`）；（`is_contiguous<1>(L)` 必须等于 `1`）。 [cuLA@6cacc37f 第 357 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L357)

<a id="gate-d193ec5ce9f53a6e"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 353 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L353)

<a id="gate-876ce77f37d089cb"></a> `L 的 mode 0 长度` 必须等于 `16`。 [cuLA@6cacc37f 第 354 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L354)

<a id="gate-6698332ea747cafe"></a> `L 的 mode 1 长度` 必须等于 `16`。 [cuLA@6cacc37f 第 355 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L355)

## collective_inverse · `CollectiveInverseTF32::compute`

<a id="gate-ca775a76a99c77dc"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 245 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L245)

<a id="gate-978eb46850ec392c"></a> `L 的 mode 0 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 246 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L246)

<a id="gate-8f3e014f95eaf669"></a> `L 的 mode 1 长度` 必须等于 `64`。 [cuLA@6cacc37f 第 247 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L247)

## collective_inverse · `CollectiveInverseTF32::compute_diagonal_inverse_NxN`

<a id="gate-c87e3f80cfd1984e"></a> `L 的秩` 必须等于 `2`。 [cuLA@6cacc37f 第 275 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L275)

<a id="gate-a185021c88c941b7"></a> `L 的 mode 0 长度` 必须等于 `N`。 [cuLA@6cacc37f 第 276 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L276)

<a id="gate-026afdb29547e26d"></a> `L 的 mode 1 长度` 必须等于 `N`。 [cuLA@6cacc37f 第 277 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L277)

## sm80_mma_array_multistage · `::operator()`

<a id="gate-9645bad989ae6615"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L201)

<a id="gate-85510c41b17ea5ec"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L201)

<a id="gate-06c00f46a4f90bac"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L202)

<a id="gate-b0061430cb836af5"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L202)

<a id="gate-c504d090eda33d25"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L188)

<a id="gate-0f60c120f9a0a2fb"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L188)

<a id="gate-878bc7ed8715303a"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L189)

<a id="gate-56d2b23962ef7ab8"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L189)

<a id="gate-1711631e24bf9e8d"></a> `TensorA` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L185)

<a id="gate-f449f3b57e040ac2"></a> `TensorA` 必须满足全局存储条件。 [cutlass@f3fde583 第 185 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L185)

<a id="gate-a9b69706bbf897b6"></a> `TensorB` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L186)

<a id="gate-cef1e13fa70b1f89"></a> `TensorB` 必须满足全局存储条件。 [cutlass@f3fde583 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L186)

<a id="gate-b40d4c1f66ae3474"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L187)

<a id="gate-30a944aa312e6eac"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L187)

<a id="gate-1e29ef9af8a9a9d2"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L184)

<a id="gate-ef15956d77816756"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L184)

<a id="gate-8b01d7346d9b1e83"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L196)

<a id="gate-487bb70c6e1e6e65"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L196)

<a id="gate-439051c16daa0250"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L198)

<a id="gate-dda0ce801e426246"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@f3fde583 第 198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L198)

<a id="gate-682304b4b9e8e328"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L197)

<a id="gate-5a872bcf5e12f899"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L197)

<a id="gate-344256cb2e7dc7f7"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L199)

<a id="gate-b2ff669b3d83168f"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L199)

<a id="gate-9edde3e198a3d24d"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L200)

<a id="gate-9a42987378b48c75"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L200)

<a id="gate-d76a373943bdfc9f"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L302)

<a id="gate-69ef1fe8c91cdf49"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L302)

<a id="gate-e245b06bb97e0e8b"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@e8ecfad7 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L303)

<a id="gate-f15e6729aaec603c"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@f3fde583 第 303 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L303)

<a id="gate-f68d7c68b3771caf"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 304 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L304)

<a id="gate-58e4baf677163568"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 304 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L304)

<a id="gate-0e8d4fe735dd665d"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@e8ecfad7 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L305)

<a id="gate-8d19b01dd73d81a5"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@f3fde583 第 305 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L305)

<a id="gate-f07f2e1f1a1efc81"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L316)

<a id="gate-fe88c009484443f1"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 316 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L316)

<a id="gate-3f567d51dd120763"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 323 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L323)

<a id="gate-2c5900fcd4318b11"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 323 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L323)

<a id="gate-fd08df1bd4524538"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L306)

<a id="gate-c39b12326db451e7"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@f3fde583 第 306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L306)

<a id="gate-3732c811c140be1d"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 317 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L317)

<a id="gate-654a4365601072bf"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 317 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L317)

<a id="gate-aae6f7b8fd02fcc5"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 324 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L324)

<a id="gate-0f816d961e38f750"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 324 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L324)

## sm80_mma_array_multistage · `CollectiveMma`

<a id="gate-021c3a64f8d2dd97"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L116)

<a id="gate-089b8f8e3b6b38fe"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L116)

<a id="gate-120b71e85fc18144"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L120)

<a id="gate-e8d701de33181735"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L120)

<a id="gate-916319f9b41dcc21"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L117)

<a id="gate-e6fbd2a185c6b7c2"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L117)

<a id="gate-5ff36e0005781e7a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L121)

<a id="gate-2653d21ef9f29a85"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L121)

<a id="gate-93c7de568402e658"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L130)

<a id="gate-c1e968c97617dd35"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L130)

<a id="gate-641afb4a26bc5d04"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L115)

<a id="gate-001c52cfb7ab642b"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L115)

<a id="gate-787946c22bb80432"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L119)

<a id="gate-82aca491c41754b9"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L119)

## sm80_mma_multistage · `::operator()`

<a id="gate-40ef1119bfa8fe73"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 192 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L192)

<a id="gate-1b2d7297b3928c02"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 481 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L481)

<a id="gate-1019a1360ab1da02"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L194)

<a id="gate-6c32c30ac98fb334"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L495)

<a id="gate-da6ee70c042825c1"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L194)

<a id="gate-ac5d103842cf43cd"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 495 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L495)

<a id="gate-f2de6e6d776bf91a"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 195 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L195)

[返回SM80 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
