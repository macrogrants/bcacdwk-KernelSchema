# SM70 collective · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm70_mma_twostage · `::operator()`

<a id="gate-c68007c264617773"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L176)

<a id="gate-269db464b061cc47"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 417 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L417)

<a id="gate-7d15ea2cc696b642"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L176)

<a id="gate-ea11d06527a58eff"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L419)

<a id="gate-cb4521370c171267"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L176)

<a id="gate-6be3216192357763"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cutlass@f3fde583 第 419 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L419)

<a id="gate-b3731c59ad880d6e"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 177 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L177)

<a id="gate-6ded4c37fc9b84a8"></a> `rank(SmemLayoutA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 418 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L418)

<a id="gate-6dccc77c41eefb21"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 178 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L178)

<a id="gate-e125e7abeee55c3c"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 419 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L419)

<a id="gate-a272746f2d250df6"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L178)

<a id="gate-fc96a8fe26597e9b"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 421 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L421)

<a id="gate-dd0342d3e2f9c1f8"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L178)

<a id="gate-b0c3d51f98d85e1a"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cutlass@f3fde583 第 421 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L421)

<a id="gate-b2de91eedeae9516"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 179 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L179)

<a id="gate-6cdae6dbe1b003f5"></a> `rank(SmemLayoutB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 420 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L420)

<a id="gate-80e3342bee9cdfcd"></a> `TensorA` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 173 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L173)

<a id="gate-28bf3bd6f56f1f5c"></a> `TensorA` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 414 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L414)

<a id="gate-2b28c122e5b7c2bb"></a> `TensorA` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L173)

<a id="gate-65d9f1199ac79d07"></a> `TensorA` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L416)

<a id="gate-e3dbf56afeab0f36"></a> `TensorA` 必须满足全局存储条件。 [cutlass@f3fde583 第 173 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L173)

<a id="gate-223ae2c443ca7639"></a> `TensorA` 必须满足全局存储条件。 [cutlass@f3fde583 第 416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L416)

<a id="gate-379834a8b68fbfc7"></a> `TensorA` 必须满足全局存储条件。 [cutlass@df18f5e4 第 174 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L174)

<a id="gate-a9bc1198ed75ef87"></a> `TensorA` 必须满足全局存储条件。 [cutlass@df18f5e4 第 415 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L415)

<a id="gate-d3aef78a12b66728"></a> `TensorB` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 174 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L174)

<a id="gate-07561dbda63590c2"></a> `TensorB` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 415 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L415)

<a id="gate-3ac7348e34fe22cd"></a> `TensorB` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L174)

<a id="gate-7c85fb2e94314a1f"></a> `TensorB` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 417 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L417)

<a id="gate-703cc404e1d837a9"></a> `TensorB` 必须满足全局存储条件。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L174)

<a id="gate-ec465ba189da7abf"></a> `TensorB` 必须满足全局存储条件。 [cutlass@f3fde583 第 417 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L417)

<a id="gate-7fc00452f6fc0d4e"></a> `TensorB` 必须满足全局存储条件。 [cutlass@df18f5e4 第 175 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L175)

<a id="gate-a95ebe81501949da"></a> `TensorB` 必须满足全局存储条件。 [cutlass@df18f5e4 第 416 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L416)

<a id="gate-c2d4ddc2e11cbce1"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 175 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L175)

<a id="gate-b35d216e6ddc1315"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 416 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L416)

<a id="gate-f9e81d9e3ff15774"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L175)

<a id="gate-e67f9bfa7dda0a3c"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L418)

<a id="gate-fbc347d7f8103e93"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 175 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L175)

<a id="gate-91b755f941dc5262"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 418 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L418)

<a id="gate-3f2a66c47eea9f24"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 176 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L176)

<a id="gate-5ff07aa59575a825"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 417 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L417)

<a id="gate-270157b50fa03d8b"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 172 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L172)

<a id="gate-50dcd07fb0df1085"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 413 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L413)

<a id="gate-ca8eabbd6d3a26eb"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L172)

<a id="gate-8ad549df35ee34e6"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L415)

<a id="gate-6e424c4c891b2d97"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L172)

<a id="gate-afcc5d10aeb4c3e7"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 415 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L415)

<a id="gate-068e2a2d3c604df0"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 173 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L173)

<a id="gate-bf00413a7b670299"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 414 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L414)

<a id="gate-95a114426d0d21c0"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 207 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L207)

<a id="gate-abe7f7a4744f5c6b"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 508 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L508)

<a id="gate-2f87f6bf7bbc2389"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L207)

<a id="gate-f6b910729c40b1ec"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 510 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L510)

<a id="gate-35b95e8645e09bfc"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L207)

<a id="gate-30a8191c9d0495d8"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 510 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L510)

<a id="gate-6d8ffc58d368409d"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@df18f5e4 第 208 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L208)

<a id="gate-13dfa663506d734a"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@df18f5e4 第 509 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L509)

<a id="gate-13d87e8da630ece8"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 208 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L208)

<a id="gate-c81e9bcd4211cf1f"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 509 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L509)

<a id="gate-d4c8e079c2615078"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L208)

<a id="gate-49184f30ec8ec7ea"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@e8ecfad7 第 511 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L511)

<a id="gate-eea49202d7f09d02"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L208)

<a id="gate-90f3de1162bf237a"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@f3fde583 第 511 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L511)

<a id="gate-8de2caf5f5db0903"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@df18f5e4 第 209 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L209)

<a id="gate-339dc47f24d29420"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@df18f5e4 第 510 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L510)

<a id="gate-29683f2af0405d79"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 209 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L209)

<a id="gate-64555453fca43cf0"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 510 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L510)

<a id="gate-a30b155972bc145d"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L209)

<a id="gate-bcf46565452c4b72"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 512 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L512)

<a id="gate-eabb82c8c2ecb594"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 209 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L209)

<a id="gate-6f5d6ff66be23ec0"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 512 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L512)

<a id="gate-56f44ad9e391459a"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 210 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L210)

<a id="gate-9dc1e74189cf3afa"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 511 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L511)

<a id="gate-5671afc24a514f14"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 210 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L210)

<a id="gate-d9966e47d88b282a"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 511 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L511)

<a id="gate-22982558f1541aa6"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@e8ecfad7 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L210)

<a id="gate-e6eff7a9a9d1c068"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@e8ecfad7 第 513 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L513)

<a id="gate-8a1d8b004fda5b4d"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L210)

<a id="gate-5cc532774f1f2e6b"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@f3fde583 第 513 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L513)

<a id="gate-3af7c11cce09def9"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L211)

<a id="gate-55bb3e19e27c0c7b"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@df18f5e4 第 512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L512)

<a id="gate-c298aa4a0e7f99db"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 220 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L220)

<a id="gate-ddff569159bb0ffc"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 521 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L521)

<a id="gate-ca2ab54d2619455c"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L221)

<a id="gate-971a60a3d54821e6"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 524 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L524)

<a id="gate-58ad773cd77d81a3"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L221)

<a id="gate-ea366b4bd3464f50"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 524 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L524)

<a id="gate-ced15efd575e34fe"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 221 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L221)

<a id="gate-ff77fbb6592070e5"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 522 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L522)

<a id="gate-b35aa36d8d41ebc2"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 225 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L225)

<a id="gate-0fdc3ae3394c3eff"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 526 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L526)

<a id="gate-138085d5d33560ea"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L227)

<a id="gate-64a6344d25e73dd7"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 530 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L530)

<a id="gate-953b6ed4ea6d6e3e"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 227 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L227)

<a id="gate-050eb4017b098d4b"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 530 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L530)

<a id="gate-dcf566a9d70d161f"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 226 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L226)

<a id="gate-90d8a3d8a4bc557d"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 527 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L527)

<a id="gate-d7763f0aeeec0b29"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cute-gemm@37f3a01e 第 211 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L211)

<a id="gate-7e927e571fe9763f"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cute-gemm@37f3a01e 第 512 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L512)

<a id="gate-5acf88f6d38428c0"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L211)

<a id="gate-47ea95826fc4c11c"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 514 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L514)

<a id="gate-6d241b9b58bcb11f"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L211)

<a id="gate-b1a538c1832f9cd0"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@f3fde583 第 514 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L514)

<a id="gate-f259f1e4203e0df4"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@df18f5e4 第 212 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L212)

<a id="gate-4a15f165b3a786d3"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@df18f5e4 第 513 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L513)

## sm70_mma_twostage · `CollectiveMma`

<a id="gate-0785b442101c7843"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 104 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L104)

<a id="gate-b516cdd0b0352390"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 347 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L347)

<a id="gate-2cf1c29cfef521a2"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L104)

<a id="gate-11bfc476594feaaf"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 349 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L349)

<a id="gate-1880a06b9a4cf4eb"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L104)

<a id="gate-e49968d7364f5e64"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L349)

[返回SM70 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8ccaedf44)
