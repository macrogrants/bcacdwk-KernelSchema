# PORTABLE epilogue · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## dispatch_policy · `Sm100PtrArrayTmaWarpSpecialized`

<a id="gate-57e734d2fdc936b7"></a> `StagesC` 最小为 `1`。 [cutlass@df18f5e4 第 224 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/dispatch_policy.hpp#L224)

<a id="gate-4ac7907055ab84e3"></a> `StagesD` 最小为 `1`。 [cutlass@e8ecfad7 第 249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/dispatch_policy.hpp#L249)

<a id="gate-85f26a794af9a5d8"></a> `StagesD` 最小为 `1`。 [cutlass@f3fde583 第 242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/dispatch_policy.hpp#L242)

<a id="gate-43f524658f5a595a"></a> `StagesD` 最小为 `1`。 [cutlass@147f5673 第 242 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/dispatch_policy.hpp#L242)

<a id="gate-ebe86527a1bcf59a"></a> `StagesD` 最小为 `1`。 [cutlass@df18f5e4 第 225 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/dispatch_policy.hpp#L225)

## dual_epilogue · `DualEpilogue::operator()`

<a id="gate-9bdfdf72ae1d5db3"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L189)

<a id="gate-e2d5dde9d20bbcf5"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L189)

<a id="gate-46cde7656105764e"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 191 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L191)

<a id="gate-879a1d2e1b15a5b6"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L187)

<a id="gate-25ef2864f5ea6d69"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L187)

<a id="gate-e0928217e75a68f5"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 189 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L189)

<a id="gate-4c9d19b84b43c641"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L184)

<a id="gate-9614cd762a031146"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L184)

<a id="gate-dfb5ad9d85cd724f"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 186 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L186)

## dual_epilogue · `SharedStorage`

<a id="gate-0647307b2cdba412"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@e8ecfad7 第 348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_epilogue.h#L348)

<a id="gate-3d3693649c229867"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@f3fde583 第 348 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_epilogue.h#L348)

<a id="gate-2401a3f2821be113"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@df18f5e4 第 350 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/45_dual_gemm/threadblock/dual_epilogue.h#L350)

## epilogue · `Epilogue`

<a id="gate-a6f24196c69ed55f"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cute-gemm@37f3a01e 第 184 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L184)

<a id="gate-75f6d7f58221ce18"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L181)

<a id="gate-777bd017495d7a74"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L179)

<a id="gate-4394464c6bde37fb"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@147f5673 第 179 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L179)

<a id="gate-5bb1ab7355f67c10"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 180 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L180)

<a id="gate-baf33c6e5c023074"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cute-gemm@37f3a01e 第 182 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L182)

<a id="gate-29457fad94f83b0d"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L179)

<a id="gate-67c2e88ec7115893"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L177)

<a id="gate-77c98df52b5a7771"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@147f5673 第 177 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L177)

<a id="gate-99a3efa9ce2a9da7"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 178 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L178)

<a id="gate-9f5cfbf3767a2923"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cute-gemm@37f3a01e 第 179 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L179)

<a id="gate-c01bc76aea6b3097"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L176)

<a id="gate-10abb4faa8f5f009"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L174)

<a id="gate-aa0627c1f114920d"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@147f5673 第 174 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L174)

<a id="gate-02d1f2ad96086f9b"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 175 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L175)

<a id="gate-742e6f2e9027e7b5"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L187)

<a id="gate-4a89f7b72207dd3c"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L184)

<a id="gate-1adf092056ea6132"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@f3fde583 第 182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L182)

<a id="gate-4329cc043e528367"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@147f5673 第 182 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L182)

<a id="gate-c9d2551bc0a7f2d9"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@df18f5e4 第 183 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L183)

## epilogue_depthwise · `EpilogueDepthwise`

<a id="gate-b19f16bb1eb85c84"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cute-gemm@37f3a01e 第 129 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L129)

<a id="gate-8a765b7afbf25eb5"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L129)

<a id="gate-48d75ab0b030d238"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L129)

<a id="gate-4fd05b7e2c9fe1f4"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cute-gemm@37f3a01e 第 126 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L126)

<a id="gate-e217c8e139a9aabe"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L126)

<a id="gate-ec94ee9634e86bb6"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L126)

<a id="gate-d4ea6f288d6f85ad"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cute-gemm@37f3a01e 第 122 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L122)

<a id="gate-02cabe0150a4dd90"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L122)

<a id="gate-61965ebd536d08c5"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L122)

## epilogue_direct_store · `EpilogueDirectStore::operator()`

<a id="gate-a6368336120cbab6"></a> `OutputOp::kCount` 最小为 `2`。 [cute-gemm@37f3a01e 第 142 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L142)

<a id="gate-2a0f70879fdb0919"></a> `OutputOp::kCount` 最小为 `2`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L142)

<a id="gate-a544098e78bcaafa"></a> `OutputOp::kCount` 最小为 `2`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L142)

## epilogue_helpers · `Epilogue`

<a id="gate-79b221bd4138440b"></a> `ElementType 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue_helpers.h#L60)

## epilogue_moe_finalize · `EpilogueMoeFusedFinalize`

<a id="gate-d938de427c23d991"></a> `InternalStrideC`、`StrideC` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L76)

<a id="gate-4336a8e2116c3d68"></a> `InternalStrideD`、`StrideD` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L77)

## epilogue_moe_finalize · `EpilogueMoeFusedFinalize::operator()`

<a id="gate-274d39c3c937eb80"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideD>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideD>())，前项的 else 分支` 生效时，`StrideD` 必须满足void 类型条件。 [flashinfer@0cb2bc9b 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L292)

<a id="gate-c1e88c4ccd31e178"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L179)

<a id="gate-f7ad29a8f9b89c1d"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L181)

<a id="gate-80edab1b522ceeb6"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L180)

<a id="gate-85f85458b25dcd61"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L178)

## epilogue_pipelined · `EpiloguePipelined`

<a id="gate-e8802b70e27bb702"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L204)

<a id="gate-0a9f35fce7c40dad"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L204)

<a id="gate-864ac38924606106"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 206 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L206)

<a id="gate-1e2525884f1fbf66"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L200)

<a id="gate-e0bc9045d26be38f"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L200)

<a id="gate-8e2894b9ffd95c20"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 202 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L202)

<a id="gate-cfef38c8c08ef4c3"></a> `OutputTileSourceIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L188)

<a id="gate-4dde8c0ed7237bd7"></a> `OutputTileSourceIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L188)

<a id="gate-81cd0200cab2537b"></a> `OutputTileSourceIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 190 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L190)

<a id="gate-da8048e36be290cc"></a> `OutputTileSourceIterator::kIterations` 必须等于 `OutputTileIterator::kIterations`。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L192)

<a id="gate-8da3021ef82e5d3f"></a> `OutputTileSourceIterator::kIterations` 必须等于 `OutputTileIterator::kIterations`。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L192)

<a id="gate-f3ff597a889efe35"></a> `OutputTileSourceIterator::kIterations` 必须等于 `OutputTileIterator::kIterations`。 [cutlass@df18f5e4 第 194 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L194)

<a id="gate-ce54e54f51170249"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L195)

<a id="gate-dbf3db6fc401d5d2"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L195)

<a id="gate-acf63f6144e7127f"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 197 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L197)

<a id="gate-2bf22309f546cf37"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@e8ecfad7 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L303)

<a id="gate-9e5790c9e4af761b"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@f3fde583 第 303 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L303)

<a id="gate-04cea51c8e2795e3"></a> 以下任选一项：（`kPartitionsK` 必须等于 `1`）；（`Base::kFragmentsPerIteration` 必须等于 `1`）。 [cutlass@df18f5e4 第 305 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_pipelined.h#L305)

## epilogue_planar_complex · `::operator()`

<a id="gate-b5b41729122f4394"></a> `kPartitionsK` 必须等于 `1`。 [cute-gemm@37f3a01e 第 315 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L315)

<a id="gate-50c3baf1443c7b93"></a> `kPartitionsK` 必须等于 `1`。 [cutlass@e8ecfad7 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L315)

<a id="gate-9919b8c906dbff3c"></a> `kPartitionsK` 必须等于 `1`。 [cutlass@f3fde583 第 315 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L315)

## epilogue_predicated_tile_iterator · `PredicatedTileIteratorPrefetch`

<a id="gate-512b4c030869d056"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L99)

<a id="gate-824715fb306ae4a9"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L99)

<a id="gate-146c4679efc6620a"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L102)

<a id="gate-671b2db9c1caaaef"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L102)

<a id="gate-a0ecf4b6bafc68c2"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L96)

<a id="gate-c1a9d3cef1d89296"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L96)

<a id="gate-d5cd3fde04822f3d"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L93)

<a id="gate-10c5f0c37b73024a"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L93)

<a id="gate-622adfd1240fa66f"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L208)

<a id="gate-8d47b61cb388ff8c"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L208)

<a id="gate-fdd947a3faa80d6e"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L206)

<a id="gate-decc3c8415a7b1b6"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L206)

<a id="gate-d9430162fdd0892b"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L207)

<a id="gate-8e7c57dbcf5e2737"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L207)

## epilogue_tensor_broadcast · `EpilogueTensorBroadcast`

<a id="gate-e47ccf51f747142a"></a> `rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 95 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L95)

<a id="gate-1dbde229eb6a48b7"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L96)

<a id="gate-77364d33997630d7"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L96)

<a id="gate-21abe1e739ea591d"></a> `rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L96)

<a id="gate-4ba8b7449ed4e33d"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L97)

<a id="gate-0b1d241d87f9cd3d"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L97)

## epilogue_tensor_broadcast · `EpilogueTensorBroadcast::operator()`

<a id="gate-89820e26b246b2f3"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 192 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L192)

<a id="gate-35e0a1675ba0298e"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L194)

<a id="gate-6a1585c3bff372db"></a> `rank(BlockCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L194)

<a id="gate-ba0efd973fc8cc5d"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 191 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L191)

<a id="gate-bc39952004b2d076"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L193)

<a id="gate-1f9c3b99bf1833a4"></a> `rank(BlockShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L193)

<a id="gate-7dc3e3148034d0f1"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cute-gemm@37f3a01e 第 189 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L189)

<a id="gate-7a6c0916e3767c42"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L191)

<a id="gate-c21f209ace5fcc14"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L191)

<a id="gate-26a96dc75f5d8100"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 190 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L190)

<a id="gate-5a0db72d62808506"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L192)

<a id="gate-89d56f4be1b259de"></a> `BlockShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L192)

[返回PORTABLE epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
