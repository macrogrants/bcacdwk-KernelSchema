# PORTABLE epilogue · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## epilogue_tensor_broadcast · `EpilogueTensorBroadcast::operator()`

<a id="gate-7fc2aa89d9c5a576"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 229 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L229)

<a id="gate-3e40d9a772723420"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L231)

<a id="gate-d632ea9e306c012f"></a> `FrgLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L231)

<a id="gate-30fa7af40eebcdb0"></a> `size(tCgBias)` 必须等于 `size(accumulators)`。 [cute-gemm@37f3a01e 第 237 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L237)

<a id="gate-37b010e298199d53"></a> `size(tCgBias)` 必须等于 `size(accumulators)`。 [cutlass@e8ecfad7 第 239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L239)

<a id="gate-abaadba8fd4936af"></a> `size(tCgBias)` 必须等于 `size(accumulators)`。 [cutlass@f3fde583 第 239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L239)

<a id="gate-9e176ec2b08b0524"></a> `size(tCgC0)` 必须等于 `size(tCgD)`。 [cute-gemm@37f3a01e 第 231 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L231)

<a id="gate-b0ea25e2f0ec38d6"></a> `size(tCgC0)` 必须等于 `size(tCgD)`。 [cutlass@e8ecfad7 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L233)

<a id="gate-581cdde21271ca6f"></a> `size(tCgC0)` 必须等于 `size(tCgD)`。 [cutlass@f3fde583 第 233 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L233)

<a id="gate-7bc031715f495981"></a> `size(tCgC1)` 必须等于 `size(tCgD)`。 [cute-gemm@37f3a01e 第 233 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L233)

<a id="gate-607a02058e6563fe"></a> `size(tCgC1)` 必须等于 `size(tCgD)`。 [cutlass@e8ecfad7 第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L235)

<a id="gate-e002c2622ce06e9f"></a> `size(tCgC1)` 必须等于 `size(tCgD)`。 [cutlass@f3fde583 第 235 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L235)

<a id="gate-eb8888209ef0cbc0"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cute-gemm@37f3a01e 第 235 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L235)

<a id="gate-75a9d7c0b29f3235"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@e8ecfad7 第 237 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L237)

<a id="gate-4f10fe041f339bc6"></a> `size(tCgD)` 必须等于 `size(accumulators)`。 [cutlass@f3fde583 第 237 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L237)

## epilogue_with_absmax · `EpilogueWithAbsMax`

<a id="gate-0aa1857dc98665ed"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 402 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L402)

<a id="gate-16d18413ff057cba"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 402 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L402)

<a id="gate-e1bff5cc70d7fa96"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 403 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L403)

<a id="gate-f707e9ead397e31d"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 400 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L400)

<a id="gate-d2938de6e8bb251b"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 400 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L400)

<a id="gate-bfddc5af25c81f9d"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 401 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L401)

<a id="gate-c39fc117d65ef05d"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L397)

<a id="gate-03f42cde7d3ed9ab"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L397)

<a id="gate-92e4eb21a8f53ee6"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 398 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L398)

## epilogue_with_broadcast · `SharedStorage`

<a id="gate-3d2a58d52f5059d1"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cute-gemm@37f3a01e 第 389 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L389)

<a id="gate-a356f46aca16be20"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cute-gemm@37f3a01e 第 1161 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1161)

<a id="gate-b57f011be7db9ca6"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L388)

<a id="gate-590dd117de3e6cf6"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 1160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1160)

<a id="gate-a1852a420610cd8f"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 388 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L388)

<a id="gate-9780245fda3b2f5d"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 1160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1160)

<a id="gate-3538731301b7abe5"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 389 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L389)

<a id="gate-0bec5cb8618c7b49"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 1161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1161)

<a id="gate-15909ae50c6b99d7"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cute-gemm@37f3a01e 第 387 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L387)

<a id="gate-f2ba7d3bb5d4ec5b"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cute-gemm@37f3a01e 第 1159 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1159)

<a id="gate-8d531dc906b001fc"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 386 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L386)

<a id="gate-b055107cc6d1431a"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 1158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1158)

<a id="gate-c306f39bb60d5433"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 386 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L386)

<a id="gate-6a18257c55197eb6"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 1158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1158)

<a id="gate-d8a93a60af155977"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 387 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L387)

<a id="gate-95f6e05070936e65"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 1159 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1159)

<a id="gate-6179966722e9bb4b"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cute-gemm@37f3a01e 第 384 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L384)

<a id="gate-c19dc8994cc99000"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cute-gemm@37f3a01e 第 1156 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1156)

<a id="gate-351bc67809a54520"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 383 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L383)

<a id="gate-c37ac3fd443469d4"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 1155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1155)

<a id="gate-d51426554e0ba4f2"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 383 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L383)

<a id="gate-e3eace35e14e048c"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 1155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1155)

<a id="gate-b13b471816622c62"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 384 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L384)

<a id="gate-0039dbe04a5e8514"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 1156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1156)

## epilogue_with_reduction · `EpilogueWithReduction`

<a id="gate-54a53c038aff4ec0"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cute-gemm@37f3a01e 第 263 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L263)

<a id="gate-51a09aeaaca46c7f"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L259)

<a id="gate-f14f827b78e9525e"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 259 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L259)

<a id="gate-60b6a36389823fb8"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 259 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L259)

<a id="gate-62566f9991e9b677"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cute-gemm@37f3a01e 第 261 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L261)

<a id="gate-6d5ea90061b24937"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L257)

<a id="gate-d085a468354b0950"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 257 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L257)

<a id="gate-90b669722202b483"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 257 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L257)

<a id="gate-6e7c269a81d3adba"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cute-gemm@37f3a01e 第 258 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L258)

<a id="gate-e1bdf285c59d0a2f"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@e8ecfad7 第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L254)

<a id="gate-df3c753860fc028b"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@f3fde583 第 254 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L254)

<a id="gate-2063211c63443401"></a> `SharedLoadIterator::Fragment::kElements` 必须等于 `OutputTileIterator::Fragment::kElements`。 [cutlass@df18f5e4 第 254 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L254)

## epilogue_with_visitor_callbacks · `EpilogueWithVisitorCallbacks`

<a id="gate-fddc3c26e7f830cc"></a> `Stages` 最大为 `2`。 [cute-gemm@37f3a01e 第 84 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L84)

<a id="gate-6c552ee8b38fd8f5"></a> `Stages` 最大为 `2`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L84)

<a id="gate-e9340e6fe21f6438"></a> `Stages` 最大为 `2`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L84)

## fused_bias_act_epilogue · `FusedBiasActEpilogue`

<a id="gate-f45828c2b1d72723"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L103)

<a id="gate-bb2410ff16622183"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L103)

<a id="gate-eba38ece8443c448"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@df18f5e4 第 105 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L105)

<a id="gate-8c2c685b8e1d499a"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L101)

<a id="gate-eab093f1b32623de"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L101)

<a id="gate-a6df3bb8c2fde5ac"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@df18f5e4 第 103 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/fused_bias_act_epilogue.h#L103)

## implicit_gemm_convolution_with_fused_epilogue · `ImplicitGemmConvolutionWithFusedEpilogue`

<a id="gate-efdc2b8a0a78c030"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cute-gemm@37f3a01e 第 113 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L113)

<a id="gate-c333575f28e543ac"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@e8ecfad7 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L113)

<a id="gate-954aa1d011626068"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@f3fde583 第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L113)

## interleaved_epilogue · `InterleavedEpilogue`

<a id="gate-953a8dc302593aeb"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cute-gemm@37f3a01e 第 146 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L146)

<a id="gate-0d8f3ec4d3862ccc"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@e8ecfad7 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L146)

<a id="gate-b7b0de98a4184c14"></a> `OutputTileIterator::Fragment::kElements` 可被 `OutputTileIterator::kElementsPerAccess` 整除。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L146)

<a id="gate-0a709d374aa3a265"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cute-gemm@37f3a01e 第 143 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L143)

<a id="gate-2683425a680eff53"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L143)

<a id="gate-96f7e11c607aee85"></a> `OutputTileIterator::kElementsPerAccess` 必须为真。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L143)

## linear_combination_bias_relu · `ArrayMaximum<bfloat16_t, ElementsPerAccess>::operator()`

<a id="gate-ab91b4112ebe94a2"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 272 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L272)

<a id="gate-36c3534cfaf4f828"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cutlass@e8ecfad7 第 272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L272)

<a id="gate-595a40a87498193f"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cutlass@f3fde583 第 272 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L272)

## linear_combination_bias_relu · `ArrayMaximum<half_t, ElementsPerAccess>::operator()`

<a id="gate-7121ae5c2d00beda"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 150 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L150)

<a id="gate-c69e6275bbefd5d0"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 189 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L189)

<a id="gate-560c6c4434087b10"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L150)

<a id="gate-0cff0167c26d96b1"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L189)

<a id="gate-1228c69d5e99e04c"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L150)

<a id="gate-bfc099f53f26f806"></a> 当 `编译分支 __CUDA_ARCH__ >= 800` 生效时，`ElementsPerAccess` 可被 `2` 整除。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L189)

## output_tile_thread_map_for_fused_bias · `RowArrangementBiasAct<Shape, WarpsRemaining, ElementsPerAccess, ElementSize, true>`

<a id="gate-2de50258410ed73c"></a> `kAccessWidth * kElementsPerAccess` 最大为 `Shape::kColumn`。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L138)

<a id="gate-9de78cca60244ccd"></a> `kAccessWidth * kElementsPerAccess` 最大为 `Shape::kColumn`。 [cutlass@f3fde583 第 138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L138)

<a id="gate-6ac2bb501d54e44d"></a> `kIterationsColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L139)

<a id="gate-a709812605d52f3d"></a> `kIterationsColumn` 必须大于 `0`。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L139)

<a id="gate-5e9e56384993bfe5"></a> `kIterationsRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L140)

<a id="gate-576830d56e192f29"></a> `kIterationsRow` 必须大于 `0`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L140)

## predicated_tile_iterator · `PredicatedTileIterator`

<a id="gate-153c46a04f3f01f2"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cute-gemm@37f3a01e 第 100 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L100)

<a id="gate-6a73774b0b8e0bdf"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L102)

<a id="gate-5656890edeb19560"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L102)

<a id="gate-98703573c2dd69ff"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L101)

<a id="gate-bafb2c67b922febf"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L103)

<a id="gate-39cb6120c548c7af"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L103)

<a id="gate-656f3dd00812bead"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L99)

<a id="gate-398a9efd51e64764"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L101)

<a id="gate-f9080797f9bacd1c"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L101)

<a id="gate-4e3a752ca1f25618"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 98 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L98)

<a id="gate-4d64eae27704ea9c"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L100)

<a id="gate-f517b963853c907f"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L100)

<a id="gate-98a30c8a546f3859"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cute-gemm@37f3a01e 第 216 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L216)

<a id="gate-ee4193402f6543ad"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L232)

<a id="gate-0c2036722dd9619b"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@f3fde583 第 232 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L232)

<a id="gate-120e02f66f44e09f"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 214 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L214)

<a id="gate-5a713c4417714c45"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L230)

[返回PORTABLE epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
