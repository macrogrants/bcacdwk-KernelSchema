# SM80 collective · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm80_mma_multistage · `::operator()`

<a id="gate-da0e37ba14a70204"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 496 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L496)

<a id="gate-492ed9c506ed6c2c"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 193 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L193)

<a id="gate-e629de9b61e30a76"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 482 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L482)

<a id="gate-6ee5df24c744a00e"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L195)

<a id="gate-13122885177f259e"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 496 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L496)

<a id="gate-3c25d5982910cdd1"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L195)

<a id="gate-98e2b7b8d49205d2"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 496 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L496)

<a id="gate-411dd2aedec1a37d"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 196 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L196)

<a id="gate-3606c22a8882ff8f"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 497 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L497)

<a id="gate-09386da784b78aa0"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 177 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L177)

<a id="gate-230d59d59beadb42"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 468 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L468)

<a id="gate-3b221015f871abb1"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L179)

<a id="gate-d1d7cc22a877deb8"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 482 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L482)

<a id="gate-cc8989e0f954a3b9"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L179)

<a id="gate-04e15598e02643c9"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 482 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L482)

<a id="gate-6d076b06783e7a6f"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 180 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L180)

<a id="gate-f30daf8ef577f52b"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 483 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L483)

<a id="gate-663e6633eedf4b5b"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 179 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L179)

<a id="gate-ebcb777e2c2d809d"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 469 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L469)

<a id="gate-f2da56652dd9bb09"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L181)

<a id="gate-e1908fee43b82339"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L483)

<a id="gate-ca236f5e070c0bff"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 181 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L181)

<a id="gate-5630265818d3031f"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L483)

<a id="gate-6b023f65b96599f9"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 182 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L182)

<a id="gate-4dddd5d2b2b11e51"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 484 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L484)

<a id="gate-aaa5ea4acb36b153"></a> `TensorA` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 174 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L174)

<a id="gate-4a34d120b1c58038"></a> `TensorA` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 465 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L465)

<a id="gate-51f5241bcd70af6f"></a> `TensorA` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L176)

<a id="gate-48a7f393a6259663"></a> `TensorA` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 479 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L479)

<a id="gate-4142fd55916ae482"></a> `TensorA` 必须满足全局存储条件。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L176)

<a id="gate-f3fa78ce58654ec1"></a> `TensorA` 必须满足全局存储条件。 [cutlass@f3fde583 第 479 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L479)

<a id="gate-c42fecdfa4d31ca9"></a> `TensorA` 必须满足全局存储条件。 [cutlass@df18f5e4 第 177 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L177)

<a id="gate-eb5c9081fdb8edc1"></a> `TensorA` 必须满足全局存储条件。 [cutlass@df18f5e4 第 480 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L480)

<a id="gate-1ac5d5d205956721"></a> `TensorB` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 175 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L175)

<a id="gate-c6c0abd062a50f40"></a> `TensorB` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 466 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L466)

<a id="gate-166d5bea40092005"></a> `TensorB` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L177)

<a id="gate-1678b9fed591dd66"></a> `TensorB` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 480 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L480)

<a id="gate-5e6a8e9d8fb4ea29"></a> `TensorB` 必须满足全局存储条件。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L177)

<a id="gate-e07c5dac35aa8e7c"></a> `TensorB` 必须满足全局存储条件。 [cutlass@f3fde583 第 480 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L480)

<a id="gate-c3ea65559130c55d"></a> `TensorB` 必须满足全局存储条件。 [cutlass@df18f5e4 第 178 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L178)

<a id="gate-dd3489ccd2d45d56"></a> `TensorB` 必须满足全局存储条件。 [cutlass@df18f5e4 第 481 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L481)

<a id="gate-338ba5e7b88f7d90"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L176)

<a id="gate-123779e2335caac0"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 467 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L467)

<a id="gate-46221196e252b823"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L178)

<a id="gate-39401c5ea5890daf"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L481)

<a id="gate-135c30d8fdbabd1b"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L178)

<a id="gate-864edf535aa81474"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 481 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L481)

<a id="gate-b0ccf3e3240819f8"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 179 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L179)

<a id="gate-938a2da3bd3fd5cb"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 482 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L482)

<a id="gate-e818f33815d2adb9"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 173 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L173)

<a id="gate-a4bc9a570875692e"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 464 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L464)

<a id="gate-c2ea8152a484f84c"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L175)

<a id="gate-b187d10291ca05e6"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 478 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L478)

<a id="gate-12635be49cb2b1f4"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 175 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L175)

<a id="gate-cd6afcde82769061"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 478 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L478)

<a id="gate-8ff15ff6dfba6c2e"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 176 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L176)

<a id="gate-e672855fa60cf60b"></a> `FrgTensorD` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 479 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L479)

<a id="gate-3afebd4cf5dbb4aa"></a> `size(gmem_tiled_copy_A)` 必须等于 `size(tiled_mma)`。 [cute-gemm@37f3a01e 第 242 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L242)

<a id="gate-7960824f3588c333"></a> `size(gmem_tiled_copy_A)` 必须等于 `size(tiled_mma)`。 [cutlass@e8ecfad7 第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L244)

<a id="gate-b527a2412ac656e7"></a> `size(gmem_tiled_copy_A)` 必须等于 `size(tiled_mma)`。 [cutlass@f3fde583 第 244 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L244)

<a id="gate-21eb03565c935c66"></a> `size(gmem_tiled_copy_A)` 必须等于 `size(tiled_mma)`。 [cutlass@df18f5e4 第 245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L245)

<a id="gate-ae71e9648fcb3b49"></a> `size(gmem_tiled_copy_B)` 必须等于 `size(tiled_mma)`。 [cute-gemm@37f3a01e 第 243 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L243)

<a id="gate-590a7caead62cc0b"></a> `size(gmem_tiled_copy_B)` 必须等于 `size(tiled_mma)`。 [cutlass@e8ecfad7 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L245)

<a id="gate-ed2f075f37bd524c"></a> `size(gmem_tiled_copy_B)` 必须等于 `size(tiled_mma)`。 [cutlass@f3fde583 第 245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L245)

<a id="gate-45ccfd126e21c75f"></a> `size(gmem_tiled_copy_B)` 必须等于 `size(tiled_mma)`。 [cutlass@df18f5e4 第 246 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L246)

<a id="gate-3748ac583c0e8c86"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cute-gemm@37f3a01e 第 187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L187)

<a id="gate-5b5fb6fe92acc447"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cute-gemm@37f3a01e 第 476 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L476)

<a id="gate-a0c6fbc2d813fb51"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L189)

<a id="gate-da3f628b8ca12312"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@e8ecfad7 第 490 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L490)

<a id="gate-b2a0bfb5faab4c7f"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L189)

<a id="gate-bf5c3195c4db7d9d"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@f3fde583 第 490 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L490)

<a id="gate-2f40c2a88699df02"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@df18f5e4 第 190 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L190)

<a id="gate-f3519865aeb57afd"></a> `gA 的 mode 0 长度` 必须等于 `A 的共享视图的 mode 0 长度`。 [cutlass@df18f5e4 第 491 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L491)

<a id="gate-3679ebb5efe371e4"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cute-gemm@37f3a01e 第 189 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L189)

<a id="gate-d214c29d8a1be1cc"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cute-gemm@37f3a01e 第 478 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L478)

<a id="gate-8c733ee6e4b609bc"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L191)

<a id="gate-88fce1fb3a11cf8a"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@e8ecfad7 第 492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L492)

<a id="gate-c568b1eb3679bc75"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L191)

<a id="gate-84261d5a6b02061d"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@f3fde583 第 492 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L492)

<a id="gate-119f8cbc3c6537de"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L192)

<a id="gate-5a61bd699d2dc9ad"></a> `gB 的 mode 0 长度` 必须等于 `B 的共享视图的 mode 0 长度`。 [cutlass@df18f5e4 第 493 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L493)

<a id="gate-f92c1763e0949c43"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 188 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L188)

<a id="gate-d96d845e1d71022d"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 477 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L477)

<a id="gate-a65a07975b5e2b3a"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L190)

<a id="gate-b853c624be8516bd"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L491)

<a id="gate-ada617679c4d9734"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L190)

<a id="gate-19d545742ade71b1"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 491 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L491)

<a id="gate-e114d11397b40be5"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 191 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L191)

<a id="gate-31ef3081a960f058"></a> `gA 的 mode 1 长度` 必须等于 `A 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 492 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L492)

<a id="gate-24e18257bfb0ea39"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 190 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L190)

<a id="gate-036ff13a71733968"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 479 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L479)

<a id="gate-7c105b348b39ff25"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L192)

<a id="gate-e0df053e5b5c63a0"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 493 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L493)

<a id="gate-18fa2fc92c007037"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L192)

<a id="gate-99c9b82e55ce7473"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 493 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L493)

<a id="gate-ed1ea1df26aa777c"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 193 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L193)

<a id="gate-fd1fef8d6a3bc748"></a> `gB 的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 494 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L494)

<a id="gate-63bfc3564a0e1e2c"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 191 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L191)

<a id="gate-1e8c754a4c16e44a"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 480 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L480)

<a id="gate-af5e24def5b91cf0"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L193)

<a id="gate-2c1ff6b1148a67a7"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L494)

<a id="gate-b993b2ff7a8ebe95"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L193)

<a id="gate-8eaa35219df19dc9"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 494 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L494)

<a id="gate-2bf9e020427a6ae4"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 194 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L194)

<a id="gate-80fd4111bc0c2b6e"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 495 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L495)

<a id="gate-9b673effc4b024a2"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 237 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L237)

<a id="gate-d8a3fe28b7ca0254"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 582 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L582)

<a id="gate-a04cc2ddfe436709"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L239)

<a id="gate-6a5de1e713de4b1b"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 596 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L596)

<a id="gate-8fb6a874767ed5ca"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L239)

[返回SM80 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
