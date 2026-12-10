# PORTABLE primitives · 编译时的形状与类型条件（17）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## prefill · `::check_small_d_compiling_states`

<a id="gate-eae86c6fdbb6538b"></a> 以下任选一项：（`kMmaAccFloat32PV` 必须等于 `0`）；（`kMmaAccFloat32PV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 98 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L98)

<a id="gate-cd7c4aba9949064e"></a> 以下任选一项：（`kMmaAccFloat32QK` 必须等于 `0`）；（`kMmaAccFloat32QK` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 97 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L97)

<a id="gate-c407bdf64bbcb72e"></a> 同时满足：（`kMmaAtomM` 必须等于 `16`）；（`kMmaAtomN` 必须等于 `8`）；（`kMmaAtomK` 必须等于 `16`）。 [ffpa-attn@3f960c61 第 89 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L89)

<a id="gate-31ad0af94af92af2"></a> 同时满足：（`kMmaTileSeqLenP` 最大为 `8`）；（`kMmaTileHeadDimV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 92 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L92)

<a id="gate-dd8e25d0c5287f69"></a> 同时满足：（`kMmaTileSeqLenQ` 最大为 `8`）；（`kMmaTileSeqLenK` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 91 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L91)

<a id="gate-3032ababedb1ef8d"></a> 以下任选一项：（`kOStorageAccFloat32` 必须等于 `0`）；（`kOStorageAccFloat32` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 99 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L99)

<a id="gate-b0f171827bc91309"></a> 同时满足：（`kPadK` 最小为 `0`）；（`kPadK` 可被 `8` 整除）。 [ffpa-attn@3f960c61 第 123 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L123)

<a id="gate-2f46321c5d8a098f"></a> 同时满足：（`kPadQ` 最小为 `0`）；（`kPadQ` 可被 `8` 整除）。 [ffpa-attn@3f960c61 第 122 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L122)

<a id="gate-b7a3ef8bfcff6a42"></a> 同时满足：（`kPadV` 最小为 `0`）；（`kPadV` 可被 `8` 整除）。 [ffpa-attn@3f960c61 第 124 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L124)

<a id="gate-3cb63c610b4d6ead"></a> 以下任选一项：（`kPersistQs2r` 必须等于 `0`）；（`kPersistQs2r` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 107 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L107)

<a id="gate-e30a55e356e7167c"></a> 当 `条件分支 (kShareSmemQKV)` 生效时，`kPersistQs2r` 必须等于 `1`。 [ffpa-attn@3f960c61 第 112 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L112)

<a id="gate-08d4fec077d1a8cf"></a> 以下任选一项：（`kPersistVs2r` 必须等于 `0`）；（`kPersistVs2r` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 109 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L109)

<a id="gate-70f1754f3c5d74c3"></a> 以下任选一项：（`kPrefetchPV` 必须等于 `0`）；（`kPrefetchPV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 104 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L104)

<a id="gate-100f0372775b27ac"></a> 以下任选一项：（`kPrefetchQK` 必须等于 `0`）；（`kPrefetchQK` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 103 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L103)

<a id="gate-3e721b9ca122d0cb"></a> 以下任选一项：（`kRegPipeKV` 必须等于 `0`）；（`kRegPipeKV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 116 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L116)

<a id="gate-6b6cb893f10ad306"></a> 以下任选一项：（`kShareSmemQKV` 必须等于 `0`）；（`kShareSmemQKV` 必须等于 `1`）。 [ffpa-attn@3f960c61 第 105 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L105)

<a id="gate-29a5bed567e5e2f1"></a> 同时满足：（`kStagePV` 必须小于 `5`）；（`kStagePV` 必须大于 `0`）。 [ffpa-attn@3f960c61 第 121 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L121)

<a id="gate-c2ffb0c905c0636a"></a> 同时满足：（`kStageQK` 必须小于 `5`）；（`kStageQK` 必须大于 `0`）。 [ffpa-attn@3f960c61 第 120 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L120)

<a id="gate-70f786368adab295"></a> 同时满足：（`kValTileSeqLenP` 必须等于 `1`）；（`kValTileHeadDimV` 必须等于 `(kHeadDim / (kMmaAtomN * kMmaTileHeadDimV))`）。 [ffpa-attn@3f960c61 第 94 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L94)

<a id="gate-757ab6ac2470f860"></a> 同时满足：（`kValTileSeqLenQ` 必须等于 `1`）；（`kValTileSeqLenK` 最大为 `16`）。 [ffpa-attn@3f960c61 第 93 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L93)

## prefill · `::sync_apply_attn_bias`

<a id="gate-884dd4520d957405"></a> 当 `条件分支 (kMmaAccFloat32)，前项的 else 分支` 生效时，`kDataType`、`__half` 必须满足“类型相同”。 [ffpa-attn@3f960c61 第 653 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L653)

## prefill · `::sync_apply_causal_mask`

<a id="gate-1afa466fa3fe5f2f"></a> 当 `条件分支 (kMmaAccFloat32)，前项的 else 分支` 生效时，`kDataType`、`__half` 必须满足“类型相同”。 [ffpa-attn@3f960c61 第 395 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L395)

## prefill · `::sync_apply_kv_mask`

<a id="gate-2bd1ec3627efdd09"></a> 当 `条件分支 (kMmaAccFloat32)，前项的 else 分支` 生效时，`kDataType`、`__half` 必须满足“类型相同”。 [ffpa-attn@3f960c61 第 322 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L322)

## prefill · `::sync_fetch_qkv_frags_s2r`

<a id="gate-4f9ab35bb92e1acf"></a> 当 `条件分支 (kTrans)` 生效时，`kNumRegs` 必须等于 `2`。 [ffpa-attn@3f960c61 第 227 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L227)

<a id="gate-1e4193655ded4375"></a> 当 `条件分支 (kTrans)，前项的 else 分支` 生效时，以下任选一项：（`kNumRegs` 必须等于 `2`）；（`kNumRegs` 必须等于 `4`）。 [ffpa-attn@3f960c61 第 247 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L247)

## prefill · `::sync_online_safe_softmax`

<a id="gate-0546c0e3d6b1ad3e"></a> 当 `条件分支 (kMmaAccFloat32)，前项的 else 分支` 生效时，`kDataType`、`__half` 必须满足“类型相同”。 [ffpa-attn@3f960c61 第 793 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L793)

## prefill · `::sync_rescaling_tiling_o`

<a id="gate-ef58524b8877911e"></a> 当 `条件分支 (kMmaAccFloat32)，前项的 else 分支` 生效时，`kDataType`、`__half` 必须满足“类型相同”。 [ffpa-attn@3f960c61 第 941 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/prefill.cuh#L941)

## pretty_print · `::mdspan_print`

<a id="gate-688961b7680638c9"></a> 同时满足：（`dimensions` 最大为 `3`）；（`dimensions` 必须大于 `0`）。 [cccl@87686768 第 226 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/pretty_print.cuh#L226)

## pretty_print · `::mdspan_to_vtk`

<a id="gate-98bfa3bf2d402638"></a> 同时满足：（`s.rank()` 最大为 `3`）；（`s.rank()` 必须大于 `0`）。 [cccl@87686768 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/pretty_print.cuh#L139)

## print_error · `::host_matrix_to_const_cute_tensor`

<a id="gate-fcb08bb3aac2e94a"></a> 当 `条件分支 (std::is_same_v<input_layout_type, cutlass::layout::ColumnMajor>)，前项的 else 分支` 生效时，`input_layout_type`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 238 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/print_error.hpp#L238)

## print_latex · `::print_latex`

<a id="gate-f77a0ee529bf3ca4"></a> `layout_a 的秩` 最大为 `Int<2>{}`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L89)

## print_latex · `::print_latex_copy`

<a id="gate-ba3344f0b4682d44"></a> `D 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 346 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L346)

<a id="gate-ed82f34aaba8b1a6"></a> `S 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 345 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L345)

## print_latex · `::print_latex_mma`

<a id="gate-3f43a5c1308f4865"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L205)

<a id="gate-62664c435aba853d"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L206)

<a id="gate-a94edc6942737a97"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L204)

## print_latex · `::print_latex_tv`

<a id="gate-82bc4910c322e030"></a> `layout_tv 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_latex.hpp#L147)

## print_svg · `::print_svg_mma`

<a id="gate-f60f6850eacfe690"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_svg.hpp#L90)

<a id="gate-b4099f5c96a58d73"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_svg.hpp#L91)

<a id="gate-f388459a7f9b5c1f"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_svg.hpp#L89)

## print_tensor · `::print_layout`

<a id="gate-a6dcb4140d99ee8b"></a> `layout 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_tensor.hpp#L50)

## proclaim_return_type · `__return_type_wrapper::operator()`

<a id="gate-821b425bd2f43ca4"></a> 当 `编译分支 _CUDA___FUNCTIONAL_PROCLAIM_RETURN_TYPE_H，编译分支 !_CCCL_CUDA_COMPILER(NVCC) &#124;&#124; defined(__CUDA_ARCH__)` 生效时，`_Ret`、`::cuda::std::invoke_result_t<_DecayFn&, _As...>` 必须满足“类型相同”。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/proclaim_return_type.h#L54)

<a id="gate-06640722b3b7c118"></a> 当 `编译分支 _CUDA___FUNCTIONAL_PROCLAIM_RETURN_TYPE_H，编译分支 !_CCCL_CUDA_COMPILER(NVCC) &#124;&#124; defined(__CUDA_ARCH__)` 生效时，`_Ret`、`::cuda::std::invoke_result_t<_DecayFn, _As...>` 必须满足“类型相同”。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/proclaim_return_type.h#L65)

<a id="gate-7a737a1f1070e21b"></a> 当 `编译分支 _CUDA___FUNCTIONAL_PROCLAIM_RETURN_TYPE_H，编译分支 !_CCCL_CUDA_COMPILER(NVCC) &#124;&#124; defined(__CUDA_ARCH__)` 生效时，`_Ret`、`::cuda::std::invoke_result_t<const _DecayFn&, _As...>` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/proclaim_return_type.h#L76)

<a id="gate-100d6df8895eeb3d"></a> 当 `编译分支 _CUDA___FUNCTIONAL_PROCLAIM_RETURN_TYPE_H，编译分支 !_CCCL_CUDA_COMPILER(NVCC) &#124;&#124; defined(__CUDA_ARCH__)` 生效时，`_Ret`、`::cuda::std::invoke_result_t<const _DecayFn, _As...>` 必须满足“类型相同”。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/proclaim_return_type.h#L87)

## proclaim_return_type.fail · `::main`

<a id="gate-79f963c1303e925f"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cccl@87686768 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/proclaim_return_type.fail.cpp#L24)

## proclaim_return_type.pass · `::test_lambda_return_type`

<a id="gate-2db8f7ddd798529e"></a> 当 `编译分支 _CCCL_CUDACC_AT_LEAST(12, 3)` 生效时，`cuda::std::invoke_result_t<Td>`、`ReturnT` 必须满足“类型相同”。 [cccl@87686768 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/proclaim_return_type.pass.cpp#L31)

<a id="gate-76f672a46504b4d8"></a> 当 `编译分支 _CCCL_CUDACC_AT_LEAST(12, 3)` 生效时，`cuda::std::invoke_result_t<Thd>`、`ReturnT` 必须满足“类型相同”。 [cccl@87686768 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/proclaim_return_type.pass.cpp#L32)

## properties · `properties`

<a id="gate-fc5f6135a8896489"></a> `const int&`、`typename Buffer::const_reference` 必须满足“类型相同”。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L47)

<a id="gate-d1c66af03af5fc47"></a> `const int*`、`typename Buffer::const_pointer` 必须满足“类型相同”。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L45)

<a id="gate-0a146f782aa9927d"></a> `const_iterator`、`typename Buffer::const_iterator` 必须满足“类型相同”。 [cccl@87686768 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L49)

<a id="gate-33751504bd473eb8"></a> `cuda::std::ptrdiff_t`、`typename Buffer::difference_type` 必须满足“类型相同”。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L43)

<a id="gate-e8584dbd21507ac7"></a> `cuda::std::reverse_iterator<const_iterator>`、`typename Buffer::const_reverse_iterator` 必须满足“类型相同”。 [cccl@87686768 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L51)

<a id="gate-074671addf641048"></a> `cuda::std::reverse_iterator<iterator>`、`typename Buffer::reverse_iterator` 必须满足“类型相同”。 [cccl@87686768 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L50)

<a id="gate-5d37ea196d202096"></a> `cuda::std::size_t`、`typename Buffer::size_type` 必须满足“类型相同”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L42)

<a id="gate-d32aa7dce6f884e6"></a> `int&`、`typename Buffer::reference` 必须满足“类型相同”。 [cccl@87686768 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L46)

<a id="gate-3712e2cc654910df"></a> `int*`、`typename Buffer::pointer` 必须满足“类型相同”。 [cccl@87686768 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L44)

<a id="gate-d042f9827b791538"></a> `int`、`typename Buffer::value_type` 必须满足“类型相同”。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L41)

<a id="gate-e59f79f9fd6ebc14"></a> `iterator`、`typename Buffer::iterator` 必须满足“类型相同”。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L48)

## properties.pass · `::test_mdspan_size`

<a id="gate-b260d63223b7ac87"></a> `decltype(MDS::static_extent(r))`、`size_t` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L70)


<a id="gate-f42ec404365ea925"></a> `decltype(MDS::static_extent(r))`、`size_t` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L70)

<a id="gate-852180817831ef7a"></a> `decltype(MDS::static_extent(r))`、`size_t` 必须满足“类型相同”。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L69)

<a id="gate-9e4592643573f9d0"></a> `decltype(MDS::static_extent(r))`、`size_t` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L70)

<a id="gate-0016bea63d9bcc31"></a> `decltype(m.extent(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L73)


<a id="gate-6e3c1a7958f9c5b0"></a> `decltype(m.extent(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L73)

<a id="gate-5e7540b147b43008"></a> `decltype(m.extent(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L72)

<a id="gate-e3babc486acc91a6"></a> `decltype(m.extent(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L73)

## properties.pass · `::test_mdspan_stride`

<a id="gate-e645757764f482c6"></a> 当 `条件分支 (m.is_strided())` 生效时，`decltype(m.stride(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L94)


<a id="gate-024a702ce33ba9b0"></a> 当 `条件分支 (m.is_strided())` 生效时，`decltype(m.stride(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L94)

<a id="gate-5a138ba907b9069a"></a> 当 `条件分支 (m.is_strided())` 生效时，`decltype(m.stride(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L93)

<a id="gate-9adc038c8bc84c35"></a> 当 `条件分支 (m.is_strided())` 生效时，`decltype(m.stride(r))`、`typename MDS::index_type` 必须满足“类型相同”。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L94)

## properties.pass · `::test_mdspan_types`

<a id="gate-0e16120b7b38f47d"></a> `decltype(MDS::is_always_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 166 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L166)


<a id="gate-355d430209552dd9"></a> `decltype(MDS::is_always_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 166 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L166)

<a id="gate-88c6b14ed3fa5100"></a> `decltype(MDS::is_always_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L170)

<a id="gate-14ff45ea22466956"></a> `decltype(MDS::is_always_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L172)

<a id="gate-81d24e5fd29f0063"></a> `decltype(MDS::is_always_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L167)


<a id="gate-c8d0ef88c042f14e"></a> `decltype(MDS::is_always_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L167)

<a id="gate-ea1695085049c277"></a> `decltype(MDS::is_always_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L171)

<a id="gate-2a9fd4ffe09f8394"></a> `decltype(MDS::is_always_strided())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 173 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L173)

<a id="gate-71498533506e8b6b"></a> `decltype(MDS::is_always_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L165)


<a id="gate-4e1ff8ced6e5a73a"></a> `decltype(MDS::is_always_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L165)

<a id="gate-50fd1c650cd86b44"></a> `decltype(MDS::is_always_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L169)

<a id="gate-b4088018a23d64ee"></a> `decltype(MDS::is_always_unique())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L171)

<a id="gate-47bdda33977290af"></a> `decltype(m.accessor())`、`const cuda::device_accessor<A>&` 必须满足“类型相同”。 [cccl@87686768 第 192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L192)


<a id="gate-1a24d076c7c69cf9"></a> `decltype(m.accessor())`、`const cuda::managed_accessor<A>&` 必须满足“类型相同”。 [cccl@87686768 第 192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L192)

<a id="gate-e70db366506bb704"></a> `decltype(m.accessor())`、`const cuda::restrict_accessor<A>&` 必须满足“类型相同”。 [cccl@87686768 第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L196)

<a id="gate-6c0594c34e022402"></a> `decltype(m.accessor())`、`const cuda::shared_memory_accessor<A>&` 必须满足“类型相同”。 [cccl@87686768 第 198 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L198)

<a id="gate-2c687d57d00a5b61"></a> `decltype(m.data_handle())`、`const H&` 必须满足“类型相同”。 [cccl@87686768 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L123)


<a id="gate-12b21c2a977b3683"></a> `decltype(m.data_handle())`、`const H&` 必须满足“类型相同”。 [cccl@87686768 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L123)

<a id="gate-c757f84aaec5cd35"></a> `decltype(m.data_handle())`、`const handle_type&` 必须满足“类型相同”。 [cccl@87686768 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L127)

<a id="gate-9a881795d54d4038"></a> `decltype(m.data_handle())`、`const handle_type&` 必须满足“类型相同”。 [cccl@87686768 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L129)

<a id="gate-acb6783ed9e169ff"></a> `decltype(m.empty())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L152)


<a id="gate-e5ee990c069761dd"></a> `decltype(m.empty())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L152)

<a id="gate-85bf74498c498857"></a> `decltype(m.empty())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L156)

<a id="gate-daf9909594ad2a8f"></a> `decltype(m.empty())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L158)

<a id="gate-cd808094566b113a"></a> `decltype(m.extents())`、`const typename MDS::extents_type&` 必须满足“类型相同”。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L132)


<a id="gate-c8056979467d73ec"></a> `decltype(m.extents())`、`const typename MDS::extents_type&` 必须满足“类型相同”。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/properties.pass.cpp#L132)

<a id="gate-2c94b282dc0346e9"></a> `decltype(m.extents())`、`const typename MDS::extents_type&` 必须满足“类型相同”。 [cccl@87686768 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L136)

<a id="gate-4ba7121d64641aab"></a> `decltype(m.extents())`、`const typename MDS::extents_type&` 必须满足“类型相同”。 [cccl@87686768 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L138)

<a id="gate-1c12f0060e01a673"></a> `decltype(m.is_exhaustive())`、`bool` 必须满足“类型相同”。 [cccl@87686768 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/properties.pass.cpp#L169)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
