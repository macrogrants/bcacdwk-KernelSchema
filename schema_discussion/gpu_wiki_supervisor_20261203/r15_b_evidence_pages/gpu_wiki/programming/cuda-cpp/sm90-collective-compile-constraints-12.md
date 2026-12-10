# SM90 collective · 编译时的形状与类型条件（12）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_mma_multistage_gmma_rs_warpspecialized · `CollectiveMma`

<a id="gate-53cbd023627db0b5"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L144)

<a id="gate-d59166ac36d27c96"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L144)

<a id="gate-6cea4dc496cc9505"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L145)

<a id="gate-70161df9198fa97d"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L147)

<a id="gate-9fa15806716e5669"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L148)

<a id="gate-387cf0b7d5de2d3c"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L148)

<a id="gate-c2b31ee90eb4b12b"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 149 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L149)

<a id="gate-424bc6a45f18b4af"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cute-gemm@37f3a01e 第 165 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L165)

<a id="gate-58534cdfd06683d1"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L166)

<a id="gate-60a10e9b7b7a5e4c"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L166)

<a id="gate-fa41f1241c084509"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 167 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L167)

<a id="gate-776bd810bcb99a6a"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 141 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L141)

<a id="gate-77fb688ea96d18b5"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L142)

<a id="gate-83a74ba03c646012"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L142)

<a id="gate-596cb4b9c4cb4e5f"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L143)

<a id="gate-1d91ece97dac1f66"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 145 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L145)

<a id="gate-472d7a1b0ae10fd4"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L146)

<a id="gate-67f34ceed763ff0e"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L146)

<a id="gate-68156cdc21dd02e1"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 147 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L147)

## sm90_mma_multistage_gmma_ss_warpspecialized · `::load`

<a id="gate-d84a98499103eac2"></a> `TensorA` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 215 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L215)

<a id="gate-bfa99991045cac30"></a> `TensorA` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L215)

<a id="gate-f81cff675f75da30"></a> `TensorA` 必须满足全局存储条件。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L215)

<a id="gate-492921142e4e97f0"></a> `TensorA` 必须满足全局存储条件。 [cutlass@df18f5e4 第 216 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L216)

<a id="gate-3b5f06c24b3d08e3"></a> `TensorB` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 216 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L216)

<a id="gate-85efe2f2cf2d6c8c"></a> `TensorB` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L216)

<a id="gate-0bd30df28663bb97"></a> `TensorB` 必须满足全局存储条件。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L216)

<a id="gate-19a6758a88a92ef2"></a> `TensorB` 必须满足全局存储条件。 [cutlass@df18f5e4 第 217 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L217)

## sm90_mma_multistage_gmma_ss_warpspecialized · `::mma`

<a id="gate-6748ea6385b3e59f"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cute-gemm@37f3a01e 第 383 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L383)

<a id="gate-b6e886244122d6f9"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@e8ecfad7 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L397)

<a id="gate-4c1374a3d7e88f7d"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L397)

<a id="gate-2f54f8c7c5a104b2"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@df18f5e4 第 398 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L398)

<a id="gate-e32136bd0ab6409f"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 377 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L377)

<a id="gate-4d1cc0aa82687e14"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L391)

<a id="gate-2beea705dd679e33"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 391 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L391)

<a id="gate-5455f3fd3eca4cf6"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 392 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L392)

<a id="gate-27dd09b74b824ebf"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 378 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L378)

<a id="gate-8bd1633bfe0b25a6"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 392 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L392)

<a id="gate-2f666ef091f3b363"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 392 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L392)

<a id="gate-49c0834809543c31"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 393 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L393)

<a id="gate-6f3fe430bc72a8da"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cute-gemm@37f3a01e 第 351 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L351)

<a id="gate-f55542588d8de047"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 351 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L351)

<a id="gate-d36bcb35454c0a98"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 351 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L351)

<a id="gate-04e3ff54317fc7bd"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@df18f5e4 第 352 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L352)

<a id="gate-9557edd22d9388b0"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cute-gemm@37f3a01e 第 353 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L353)

<a id="gate-edf37aa37c5ddb82"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 353 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L353)

<a id="gate-e852fa818a8cafd9"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L353)

<a id="gate-67ede7dc2ad47bca"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@df18f5e4 第 354 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L354)

<a id="gate-45e833de037df9ef"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 349 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L349)

<a id="gate-4447a83d5517a9e8"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 349 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L349)

<a id="gate-a28698bad8e2fbde"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L349)

<a id="gate-73cb81305054b915"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 350 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L350)

<a id="gate-d325ecccead1334f"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 350 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L350)

<a id="gate-fe07443d08f578ad"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L350)

<a id="gate-606ef4af1f7f9b81"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L350)

<a id="gate-2d2b15c8046d3da2"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 351 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L351)

<a id="gate-01679b5202c21002"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 348 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L348)

<a id="gate-bd7d24e038d81df1"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L348)

<a id="gate-e947a10c3501cba1"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 348 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L348)

<a id="gate-48d0eb11b66377ba"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 349 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L349)

<a id="gate-ca7c0e25057af966"></a> `A 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 373 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L373)

<a id="gate-a9c99d193e21b316"></a> `A 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L387)

<a id="gate-564ef8fb0e616e37"></a> `A 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 387 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L387)

<a id="gate-db1567f768c68849"></a> `A 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@df18f5e4 第 388 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L388)

<a id="gate-eb4024cfc21dd4c2"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 374 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L374)

<a id="gate-abdf84edc57713bf"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L388)

<a id="gate-2f9987d2354644b8"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 388 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L388)

<a id="gate-aafcca372b3b860c"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 389 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L389)

<a id="gate-49cb74f221ba64b1"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cute-gemm@37f3a01e 第 375 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L375)

<a id="gate-2fc9fa55bf7ea7c9"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L389)

<a id="gate-9dfad3d28048f82f"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 389 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L389)

<a id="gate-0d66c918ef932cf0"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@df18f5e4 第 390 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L390)

<a id="gate-01a4ca314e11eea2"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cute-gemm@37f3a01e 第 376 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L376)

<a id="gate-32fb9ff2a8fe5431"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@e8ecfad7 第 390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L390)

<a id="gate-81f17de907312541"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@f3fde583 第 390 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L390)

<a id="gate-bf7549df3dfa93ca"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@df18f5e4 第 391 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L391)

<a id="gate-d6b00339398e8590"></a> 同时满足：（`stride<0>(typename TiledMma::ALayout{})` 必须等于 `0`）；（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::ALayout{})` 必须等于 `NumThreadsPerWarpGroup`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@e8ecfad7 第 365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L365)

<a id="gate-37511c7b099f6876"></a> 同时满足：（`stride<0>(typename TiledMma::ALayout{})` 必须等于 `0`）；（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::ALayout{})` 必须等于 `NumThreadsPerWarpGroup`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@f3fde583 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L365)

<a id="gate-81a1ef51dbc0bc83"></a> 同时满足：（`stride<0>(typename TiledMma::ALayout{})` 必须等于 `0`）；（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::ALayout{})` 必须等于 `NumThreadsPerWarpGroup`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@df18f5e4 第 366 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L366)

## sm90_mma_multistage_gmma_ss_warpspecialized · `CollectiveMma`

<a id="gate-229085ec408135da"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 116 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L116)

<a id="gate-c8e7b1c1ceb157e3"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L116)

<a id="gate-c6975b4bb002af65"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L116)

<a id="gate-48dbfef4c4d142cc"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 117 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L117)

<a id="gate-cc2d8cee3f67caae"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 120 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L120)

<a id="gate-a4dd80b6fceceedb"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L120)

<a id="gate-85d5412e6a1e1643"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L120)

<a id="gate-774799bbab158bfa"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 121 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L121)

<a id="gate-b5083893b898209f"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 117 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L117)

<a id="gate-3a1effd70da55892"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L117)

<a id="gate-75aa0a4208776a28"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L117)

<a id="gate-fc286f0d8334b817"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 118 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L118)

<a id="gate-ca7215e9faa99de9"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 121 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L121)

<a id="gate-196c3cfcf0c87f65"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L121)

<a id="gate-ea7477b70f1327f3"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L121)

<a id="gate-7747306beab2ebea"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L122)

<a id="gate-f4b31f647803e5bc"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cute-gemm@37f3a01e 第 130 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L130)

<a id="gate-5e51550186a6e083"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L130)

<a id="gate-78fa07ae4ac7cad9"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L130)

<a id="gate-6f637a172900065e"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 131 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L131)

<a id="gate-77a7a5bba8949575"></a> 同时满足：（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cute-gemm@37f3a01e 第 131 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L131)

<a id="gate-d5adb5d9e6817c9e"></a> 同时满足：（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L131)

<a id="gate-e809697063ade217"></a> 同时满足：（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 131 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L131)

<a id="gate-dff4533eb22a691b"></a> 同时满足：（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 132 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L132)

<a id="gate-ad2e181f16b841c6"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 115 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L115)

<a id="gate-e1f17710f65b2889"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L115)

<a id="gate-00d885f5ac44e191"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L115)

<a id="gate-4de1dec00127ce35"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 116 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L116)

<a id="gate-909e7ef5b58083b1"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 119 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L119)

<a id="gate-65e3bacd218b791f"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L119)

<a id="gate-00215edc530efa7a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L119)

<a id="gate-c6fe1a37ed9d378e"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 120 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L120)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
