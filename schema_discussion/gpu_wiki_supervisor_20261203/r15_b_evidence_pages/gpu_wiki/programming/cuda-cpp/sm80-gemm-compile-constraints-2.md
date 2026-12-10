# SM80 gemm · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## default_mma_core_sm80 · `DefaultMmaCore`

<a id="gate-a26a35f1de95709f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 476 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L476)

<a id="gate-c9373e927e6e041e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 987 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L987)

<a id="gate-29921d295e8f8750"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 1137 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1137)

<a id="gate-2dbd1caf3a631b99"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 1272 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1272)

<a id="gate-710392809768b964"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 1413 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1413)

<a id="gate-9627ddfe52dad0a3"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 1553 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1553)

<a id="gate-c368b0e2d90f02bd"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 1692 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1692)

<a id="gate-efaac393551ce498"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 1846 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1846)

<a id="gate-6e52a2d7c656730f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 1989 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1989)

<a id="gate-07676e6d1c9da7f5"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 2147 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2147)

<a id="gate-cd33d3b77fdda5db"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 2298 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2298)

<a id="gate-38a16049c59ffbde"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@df18f5e4 第 2459 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2459)

<a id="gate-74acaf11d865a00d"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 2018 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2018)

<a id="gate-044e00eb8b0b536b"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 2173 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2173)

<a id="gate-01269be3b17abf8d"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 2330 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2330)

<a id="gate-216c59dd125ade98"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cute-gemm@37f3a01e 第 2487 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2487)

<a id="gate-30de8f69397c455a"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 2054 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2054)

<a id="gate-d678f696f4aa5a68"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 2209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2209)

<a id="gate-a59f969b0052f421"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 2366 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2366)

<a id="gate-664a94c137f2e27a"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@e8ecfad7 第 2523 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2523)

<a id="gate-0cc641314aaba24e"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 2053 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2053)

<a id="gate-d7dd68ce1ef0d360"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 2208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2208)

<a id="gate-c7ac622405b175bf"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 2365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2365)

<a id="gate-a52264cf4f1c05bc"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@f3fde583 第 2522 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2522)

<a id="gate-7cdf13c74c19a418"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@147f5673 第 2053 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2053)

<a id="gate-186710c103c05616"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@147f5673 第 2208 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2208)

<a id="gate-6bea341856df0a5e"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@147f5673 第 2365 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2365)

<a id="gate-754597e39579e8fe"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@147f5673 第 2522 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2522)

<a id="gate-dd3b83fde433d604"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@df18f5e4 第 2053 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2053)

<a id="gate-84bdb8acaf60403d"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@df18f5e4 第 2208 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2208)

<a id="gate-19b688562c7f0416"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@df18f5e4 第 2365 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2365)

<a id="gate-b8476b429aa87740"></a> 同时满足：（`WarpShape::kM` 可被 `WarpNumThreadsM` 整除）；（`WarpShape::kN` 可被 `WarpNumThreadsN` 整除）。 [cutlass@df18f5e4 第 2522 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2522)

<a id="gate-824868b8e2cf7ca1"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 129 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L129)

<a id="gate-d503a6b2d2272b1f"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 248 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L248)

<a id="gate-534c815e6af07736"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 480 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L480)

<a id="gate-8f444a0003150643"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 991 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L991)

<a id="gate-f330192dc71a4838"></a> `WarpCount::kCount` 必须大于 `1`。 [cute-gemm@37f3a01e 第 1141 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1141)

<a id="gate-1e88bb06bd50dccd"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L130)

<a id="gate-d329c5920aeae3fd"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L249)

<a id="gate-def8c0bfcbe5ebf5"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L481)

<a id="gate-b5116081be0a4394"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 992 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L992)

<a id="gate-d617717dca0edca9"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@e8ecfad7 第 1142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1142)

<a id="gate-3e55ad538bb687f3"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L129)

<a id="gate-7d3f482f2f5704d9"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 248 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L248)

<a id="gate-f61835ca2220f19b"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 991 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L991)

<a id="gate-5d4e1e3efc155623"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@f3fde583 第 1141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1141)

<a id="gate-c820c5f8ac526b02"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@147f5673 第 129 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L129)

<a id="gate-dee2eba90e47ae56"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@147f5673 第 248 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L248)

<a id="gate-06d981de4567ac61"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@147f5673 第 480 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L480)

<a id="gate-289d2498f4ce43ec"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@147f5673 第 991 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L991)

<a id="gate-919142d658c8492c"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@147f5673 第 1141 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1141)

<a id="gate-882a022575181425"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L129)

<a id="gate-1bbc9fa31c6d69ea"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@df18f5e4 第 248 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L248)

<a id="gate-716296e1b501949c"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@df18f5e4 第 480 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L480)

<a id="gate-39122ea35a8cab47"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@df18f5e4 第 991 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L991)

<a id="gate-e9d20bdbc34e5338"></a> `WarpCount::kCount` 必须大于 `1`。 [cutlass@df18f5e4 第 1141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1141)

<a id="gate-25a8791b04e7f87f"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 1156 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1156)

<a id="gate-f9a73217491980e8"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 1157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1157)

<a id="gate-d3044e1babddd281"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）。 [cutlass@f3fde583 第 1156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1156)

<a id="gate-ed5c4bb856c45299"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）。 [cutlass@147f5673 第 1156 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1156)

<a id="gate-9480e3f650c731c6"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 1156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1156)

<a id="gate-e0141dafcb72874f"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddComplexFastF32` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 1006 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1006)

<a id="gate-ed786319cff3fea9"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddComplexFastF32` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 1007 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1007)

<a id="gate-926df418b599c5ef"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddComplexFastF32` 必须满足“类型相同”）。 [cutlass@f3fde583 第 1006 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1006)

<a id="gate-ad6ef2de56f0b13d"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddComplexFastF32` 必须满足“类型相同”）。 [cutlass@147f5673 第 1006 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1006)

<a id="gate-ba8e2212c3249749"></a> 以下任选一项：（`Operator`、`arch::OpMultiplyAddComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddGaussianComplex` 必须满足“类型相同”）；（`Operator`、`arch::OpMultiplyAddComplexFastF32` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 1006 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1006)

## default_mma_core_sparse_sm80 · `DefaultSparseMmaCore`

<a id="gate-e303683de832e32d"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 178 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L178)

<a id="gate-c42da397c3207631"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 344 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L344)

<a id="gate-79f2b7f9d3dbb597"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 534 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L534)

<a id="gate-0abf23476f399b4f"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 714 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L714)

<a id="gate-308795856cbac8d5"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L178)

<a id="gate-2c10dd9732a76f24"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 364 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L364)

<a id="gate-1247886dc5dd7493"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 554 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L554)

<a id="gate-24a5eae0ea0b60aa"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 745 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L745)

<a id="gate-8a672a03ac862011"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L178)

<a id="gate-bbadc18fc698adfc"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 364 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L364)

<a id="gate-52ab66c8ceb4b2ee"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 554 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L554)

<a id="gate-ad7236dbe26bdf29"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 745 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L745)

## default_mma_tensor_op_sm80 · `DefaultMmaTensorOp`

<a id="gate-cd235e4cb8afe89a"></a> `ElementA`、`ElementB` 必须不满足“类型相同”。 [cute-gemm@37f3a01e 第 267 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L267)

<a id="gate-d60654f21d924390"></a> `ElementA`、`ElementB` 必须不满足“类型相同”。 [cutlass@e8ecfad7 第 267 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L267)

<a id="gate-3323e72402f9f64b"></a> `ElementA`、`ElementB` 必须不满足“类型相同”。 [cutlass@e8ecfad7 第 335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L335)

<a id="gate-bda05cb0f4431783"></a> `ElementA`、`ElementB` 必须不满足“类型相同”。 [cutlass@f3fde583 第 267 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L267)

<a id="gate-426146b163ec8b83"></a> `ElementA`、`ElementB` 必须不满足“类型相同”。 [cutlass@f3fde583 第 335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L335)

## default_multistage_mma_complex_core_sm80 · `DefaultMultistageMmaComplexCore`

<a id="gate-82bb4cdf42af35ab"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 133 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L133)

<a id="gate-e92e2621bfd18892"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 264 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L264)

<a id="gate-56106f275ed582dc"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 395 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L395)

<a id="gate-3e42215c3ebdf381"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 527 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L527)

<a id="gate-5d70626000c573e8"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 659 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L659)

<a id="gate-a9e7a0a8b03fd816"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 789 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L789)

<a id="gate-a9af4e38e2f4fb95"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 920 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L920)

<a id="gate-47328efff0c88f17"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1051 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1051)

<a id="gate-275993b148834e6d"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1184 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1184)

<a id="gate-944d9905a4024b6e"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1354 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1354)

<a id="gate-6cf3353becb982a7"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1521 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1521)

<a id="gate-e157d4f877c59e90"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cute-gemm@37f3a01e 第 1694 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1694)

<a id="gate-9d3e8cfb93a55c71"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L133)

<a id="gate-dc3663dfd5eac8af"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 264 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L264)

<a id="gate-f0aab68a2d0dabaa"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 395 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L395)

<a id="gate-994dc61ce570ce73"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 527 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L527)

<a id="gate-4df740b6f5516244"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 659 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L659)

<a id="gate-818e5637a545e706"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 789 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L789)

<a id="gate-d50258d6344d8817"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 920 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L920)

<a id="gate-cf2b91afc7b38e75"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1051 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1051)

<a id="gate-b2cc99fd7508ed53"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1184)

<a id="gate-a49b22d5985aef8a"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1354 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1354)

<a id="gate-7ae66edef179c81b"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1521 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1521)

<a id="gate-a56bd32d088f44a6"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@e8ecfad7 第 1694 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1694)

<a id="gate-919a41df2b95b9c1"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L133)

<a id="gate-1ad72a260e74b864"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 264 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L264)

<a id="gate-b5ddfef3e6ec35dc"></a> 同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [cutlass@f3fde583 第 395 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L395)

[返回SM80 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
