# SM90 collective · 编译时的形状与类型条件（13）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_mma_tma_gmma_rs_warpspecialized · `::mma`

<a id="gate-6cc3a02575ee107b"></a> `InternalSmemCopyAtomA` 必须排除void 类型条件。 [cute-gemm@37f3a01e 第 495 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L495)

<a id="gate-ff94fc8006bfd167"></a> `InternalSmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 512 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L512)

<a id="gate-f8f41708ad5dace1"></a> `InternalSmemCopyAtomA` 必须排除void 类型条件。 [cutlass@f3fde583 第 512 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L512)

<a id="gate-5e0728fac29357f8"></a> `InternalSmemCopyAtomA` 必须排除void 类型条件。 [cutlass@df18f5e4 第 513 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L513)

<a id="gate-8bb7906e68820545"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 548 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L548)

<a id="gate-04384271f2a90ed1"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 578 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L578)

<a id="gate-bc850420d496969a"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 578 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L578)

<a id="gate-09cb999186ebed4b"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 579 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L579)

<a id="gate-f9756ab2447233ac"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 549 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L549)

<a id="gate-3d147be4af215749"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 579 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L579)

<a id="gate-b3343c8dcb18e7e4"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 579 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L579)

<a id="gate-d38023479262b8b1"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 580 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L580)

<a id="gate-19c7ff914144948f"></a> `InternalSmemCopyAtomB` 必须满足void 类型条件。 [cute-gemm@37f3a01e 第 497 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L497)

<a id="gate-fb14fd9117041555"></a> `InternalSmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 514 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L514)

<a id="gate-9edbdeef0a18ee17"></a> `InternalSmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 514 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L514)

<a id="gate-36209c728aea0cb7"></a> `InternalSmemCopyAtomB` 必须满足void 类型条件。 [cutlass@df18f5e4 第 515 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L515)

<a id="gate-45b52da13589f8e2"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 493 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L493)

<a id="gate-ecbf9500dfc3fcef"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 510 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L510)

<a id="gate-2db517fdba69e10d"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 510 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L510)

<a id="gate-2c63ff2c55aee19e"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 511 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L511)

<a id="gate-6dc1274a4b00e84c"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 494 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L494)

<a id="gate-85c98140e10ffb57"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 511 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L511)

<a id="gate-37eb49012006c12a"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 511 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L511)

<a id="gate-00ae59233dee2e2b"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L512)

<a id="gate-b4381cd6586685fb"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 491 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L491)

<a id="gate-445723b9055e0fe0"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L508)

<a id="gate-aff308e2c21eff78"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 508 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L508)

<a id="gate-e2548a2f0ae6f04b"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 509 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L509)

<a id="gate-743807bc4e1f298a"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 492 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L492)

<a id="gate-3e5fc78485f68d09"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 509 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L509)

<a id="gate-5ce26069d47dfa07"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 509 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L509)

<a id="gate-28ac34f6f01cd27f"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 510 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L510)

<a id="gate-39c0431ef4298bd6"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 490 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L490)

<a id="gate-331cc21e54a3283c"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 507 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L507)

<a id="gate-cece8202840c2b73"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 507 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L507)

<a id="gate-06a6a1a308ce251f"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 508 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L508)

<a id="gate-f6a4facea5d3bfec"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 544 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L544)

<a id="gate-85339225dae85c8b"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 574 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L574)

<a id="gate-d887cfcc2bb507dc"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 574 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L574)

<a id="gate-d2fba712da0ace42"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@df18f5e4 第 575 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L575)

<a id="gate-131b29976eb1e2f7"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 540 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L540)

<a id="gate-ba4c8b75411ead2b"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 570 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L570)

<a id="gate-f81e086a7eb9e630"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 570 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L570)

<a id="gate-8c0d0bf357aa488b"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 571 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L571)

<a id="gate-2ffa5d7b5b478563"></a> `tCsA_copy_view 的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 542 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L542)

<a id="gate-2fe90c01d4c3a563"></a> `tCsA_copy_view 的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L572)

<a id="gate-c0eae29176e7316a"></a> `tCsA_copy_view 的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 572 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L572)

<a id="gate-e6d12279828c1a13"></a> `tCsA_copy_view 的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 573 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L573)

<a id="gate-24a1500ccc1f7029"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 545 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L545)

<a id="gate-9476724c58d07f26"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 575 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L575)

<a id="gate-25e372e82182717c"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 575 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L575)

<a id="gate-5271dc000f6f41e6"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 576 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L576)

<a id="gate-9293ba96d4273e7f"></a> `A 的寄存器分片的 mode 2 长度` 必须大于 `_2{}`。 [cutlass@e8ecfad7 第 580 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L580)

<a id="gate-60df51e46914e7bd"></a> `A 的寄存器分片的 mode 2 长度` 必须大于 `_2{}`。 [cutlass@f3fde583 第 580 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L580)

<a id="gate-cce8be9efaa7f35c"></a> `A 的寄存器分片的 mode 2 长度` 必须大于 `_2{}`。 [cutlass@df18f5e4 第 581 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L581)

<a id="gate-d6b1263cae223b7a"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 541 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L541)

<a id="gate-ba4f9c7acd2069e9"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 571 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L571)

<a id="gate-bab484f4e538459a"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 571 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L571)

<a id="gate-d493c443748798b9"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 572 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L572)

<a id="gate-0084669ac800377f"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cute-gemm@37f3a01e 第 546 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L546)

<a id="gate-5f0e1f3dfa6e66ee"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 576 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L576)

<a id="gate-ac0904bdd2e359dd"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 576 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L576)

<a id="gate-9f678a49574a08b5"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@df18f5e4 第 577 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L577)

<a id="gate-e0744b8388c4db62"></a> `tCsA_copy_view 的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 543 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L543)

<a id="gate-f3ec575f5ba553f9"></a> `tCsA_copy_view 的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 573 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L573)

<a id="gate-b2fc8bd336875c9b"></a> `tCsA_copy_view 的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 573 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L573)

<a id="gate-8c90ca84787b1c80"></a> `tCsA_copy_view 的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 574 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L574)

<a id="gate-c00f9bd5614fa873"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cute-gemm@37f3a01e 第 547 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L547)

<a id="gate-e111c25810a3cfc4"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@e8ecfad7 第 577 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L577)

<a id="gate-b28d8ebcf335f7d2"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@f3fde583 第 577 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L577)

<a id="gate-032bd195d1041a6c"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@df18f5e4 第 578 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L578)

<a id="gate-7e71278b185df1ca"></a> 同时满足：（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@e8ecfad7 第 538 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L538)

<a id="gate-9bb4a53e2509d16d"></a> 同时满足：（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@f3fde583 第 538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L538)

<a id="gate-0534472d1ad31290"></a> 同时满足：（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@df18f5e4 第 539 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L539)

## sm90_mma_tma_gmma_rs_warpspecialized · `CollectiveMma`

<a id="gate-47b3abc052aeb143"></a> 以下任选一项：（`SwapAB` 必须为假）；（`TransposeB` 必须为假）。 [cute-gemm@37f3a01e 第 187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L187)

<a id="gate-d2f4d898426df30f"></a> 以下任选一项：（`SwapAB` 必须为假）；（`TransposeB` 必须为假）。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L192)

<a id="gate-81e83ffd684aea6a"></a> 以下任选一项：（`SwapAB` 必须为假）；（`TransposeB` 必须为假）。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L192)

<a id="gate-18b65c37f571efe7"></a> 以下任选一项：（`SwapAB` 必须为假）；（`TransposeB` 必须为假）。 [cutlass@df18f5e4 第 193 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L193)

<a id="gate-3779c89f534772b1"></a> 以下任选一项：（`TransposeB` 必须为假）；（`(((size<1>(SmemLayoutB{}) * sizeof_bits<InternalElementB>::value)) / 8)` 必须等于 `128`）。 [cute-gemm@37f3a01e 第 190 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L190)

<a id="gate-f8724888a628cd77"></a> 以下任选一项：（`TransposeB` 必须为假）；（`(cutlass::bits_to_bytes((size<1>(SmemLayoutB{}) * sizeof_bits<InternalElementB>::value)))` 必须等于 `128`）。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L195)

<a id="gate-9fc1331306a5e5ec"></a> 以下任选一项：（`TransposeB` 必须为假）；（`(cutlass::bits_to_bytes((size<1>(SmemLayoutB{}) * sizeof_bits<InternalElementB>::value)))` 必须等于 `128`）。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L195)

<a id="gate-fb73c7cd13ba038c"></a> 以下任选一项：（`TransposeB` 必须为假）；（`(cutlass::bits_to_bytes((size<1>(SmemLayoutB{}) * sizeof_bits<InternalElementB>::value)))` 必须等于 `128`）。 [cutlass@df18f5e4 第 196 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L196)

<a id="gate-a8e3a02c20730bb6"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 143 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L143)

<a id="gate-3f14c3178a8ca8b7"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L148)

<a id="gate-4f4343a81763d06e"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L148)

<a id="gate-1c49b31a7e1d8722"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 149 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L149)

<a id="gate-6c303aa24623c5a2"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L147)

<a id="gate-1b0d3546feb7091f"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L152)

<a id="gate-0f069e2ba27a613b"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L152)

<a id="gate-e2a456c5bfcd1b9f"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 153 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L153)

<a id="gate-45293dc42985de45"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 144 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L144)

<a id="gate-c4d6a14cad4b34a7"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L149)

<a id="gate-8e9079f4ab51e21d"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L149)

<a id="gate-6ace23567e99101b"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 150 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L150)

<a id="gate-c0c80bf6ba6658d2"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 148 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L148)

<a id="gate-58af4470ae0ea7e8"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L153)

<a id="gate-3394b92c922b730c"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L153)

<a id="gate-991c1d06ae925485"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 154 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L154)

<a id="gate-2da56a9275f01ca8"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cute-gemm@37f3a01e 第 169 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L169)

<a id="gate-a741258a775d8c31"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L174)

<a id="gate-036fe9d227e5b221"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L174)

<a id="gate-36b6a14006a3a5c7"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 175 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L175)

<a id="gate-a099b22a45bba8e9"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cute-gemm@37f3a01e 第 209 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L209)

<a id="gate-91f7700db5676346"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L214)

<a id="gate-07461a7bad33113c"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L214)

<a id="gate-43789d336561615a"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@df18f5e4 第 215 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L215)

<a id="gate-1589683aa08d5407"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 173 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L173)

<a id="gate-bffa56ab883ed129"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L178)

<a id="gate-2581a46b639b6950"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L178)

<a id="gate-20dc8387f6c6dee1"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 179 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L179)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
