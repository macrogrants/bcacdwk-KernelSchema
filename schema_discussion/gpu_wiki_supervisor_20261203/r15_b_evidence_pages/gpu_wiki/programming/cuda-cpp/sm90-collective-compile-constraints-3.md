# SM90 collective · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_gmma_builder · `CollectiveBuilder`

<a id="gate-18e4fede163dcd66"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 616 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L616)

<a id="gate-310f490dfddfd042"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 757 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L757)

<a id="gate-edb5618f90e83444"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 855 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L855)

<a id="gate-f4862fee3a9df54b"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 954 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L954)

<a id="gate-6332f1828d02468c"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L117)

<a id="gate-e67fb126ff928ec9"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L218)

<a id="gate-ef0e80bb171037aa"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L235)

<a id="gate-e288338740243b99"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L408)

<a id="gate-9b56e212f03cafb2"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L556)

<a id="gate-f296bea4eed2e194"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 655 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L655)

<a id="gate-ea77164d6eae225e"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 796 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L796)

<a id="gate-194654553be64777"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 899 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L899)

<a id="gate-38091e1f47002f6d"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1003 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1003)

<a id="gate-fc760a0906c5b124"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1105)

<a id="gate-9639500ace53684f"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L117)

<a id="gate-0028019796879655"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L218)

<a id="gate-58eaad6ae78a8397"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L228)

<a id="gate-da8924645bad8026"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 401 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L401)

<a id="gate-463ad5c0a5c83d5e"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 549 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L549)

<a id="gate-2f66160217ee6b47"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 648 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L648)

<a id="gate-fe75c3d5124f16d8"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 789 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L789)

<a id="gate-8ae637b9aabdfb5f"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 892 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L892)

<a id="gate-7421d5760a51e238"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 996 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L996)

<a id="gate-25a8e840dbd21a1d"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1098 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1098)

<a id="gate-0a22346d67787bac"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 235 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L235)

<a id="gate-7b10f5b210b7a894"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 408 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L408)

<a id="gate-4ed608a47aba3b09"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 556 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L556)

<a id="gate-beecbbd5b6056601"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 655 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L655)

<a id="gate-852f6a1295b2d73a"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 796 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L796)

<a id="gate-8aacca76abe30e7c"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 899 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L899)

<a id="gate-70faca4825e027dc"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1003 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1003)

<a id="gate-3359c186f1bcc06b"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1105 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1105)

<a id="gate-6f2afe5ccc5337a5"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 228 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L228)

<a id="gate-6a4404b969813643"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 399 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L399)

<a id="gate-d8634c1816513220"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 545 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L545)

<a id="gate-e47046dba15b1484"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 642 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L642)

<a id="gate-944203f91ed7886c"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 783 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L783)

<a id="gate-37e23fc5bb294441"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 886 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L886)

<a id="gate-ecad34358ce9a450"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 990 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L990)

<a id="gate-d13c13b3d58f9c19"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 1078 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1078)

<a id="gate-b6db0e900ca7e8c3"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cute-gemm@37f3a01e 第 522 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L522)

<a id="gate-f12b6f08d1a0337c"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@e8ecfad7 第 550 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L550)

<a id="gate-c9045e98577eef95"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@f3fde583 第 543 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L543)

<a id="gate-4b6cde8c50251f5e"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@71275920 第 550 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L550)

<a id="gate-c92ed5c62703d7ec"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@df18f5e4 第 539 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L539)

<a id="gate-f7017623fb86d091"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 192 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L192)

<a id="gate-c71ae81c6692f040"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 294 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L294)

<a id="gate-0408d2f15622449a"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 415 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L415)

<a id="gate-cc728cdacac14efc"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 519 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L519)

<a id="gate-cc2e13dfe65ee591"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 612 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L612)

<a id="gate-35f172403c91bc97"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 755 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L755)

<a id="gate-9d0ba6d54fb108dc"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 853 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L853)

<a id="gate-1ffbcd6be03e00f6"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 952 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L952)

<a id="gate-bfd12c71ef788b19"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L115)

<a id="gate-564d7daa90ed08cd"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L216)

<a id="gate-8501a7413d763bf8"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L233)

<a id="gate-9b09c6c5d9f4d04f"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L404)

<a id="gate-43e143fcfc186f56"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 547 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L547)

<a id="gate-89ef04f20a499ce5"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 651 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L651)

<a id="gate-cf483516c3e94b2a"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 794 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L794)

<a id="gate-7015ebbc87c2c471"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 897 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L897)

<a id="gate-67c005904f77bb64"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1001 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1001)

<a id="gate-f8c5d31c0d6c1d88"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1103)

<a id="gate-bbf67416aeb9d330"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L115)

<a id="gate-11ef57bddb5faa5c"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L216)

<a id="gate-6eb7ed3ff6bf27be"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 226 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L226)

<a id="gate-0a73906c8a2dd86b"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L397)

<a id="gate-d77ecb592e10b773"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 540 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L540)

<a id="gate-758188137c10abcc"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 644 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L644)

<a id="gate-edeb14cd295dfc71"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 787 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L787)

<a id="gate-950d9f38ec049f7b"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 890 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L890)

<a id="gate-fa2b3edeabf4e5f5"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 994 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L994)

<a id="gate-9fd08e1600ca7dcb"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 1096 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1096)

<a id="gate-72676771d8581e06"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 233 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L233)

<a id="gate-b508e8a1eb8a7c2a"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 404 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L404)

<a id="gate-46138c250dbc86cd"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 547 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L547)

<a id="gate-c0056f08b52fdc98"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 651 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L651)

<a id="gate-23b4e2e6cbf33e6b"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 794 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L794)

<a id="gate-7b34525384bb3dab"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 897 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L897)

<a id="gate-0a5938f9371d8c2c"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 1001 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1001)

<a id="gate-59696e1265938b05"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 1103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1103)

<a id="gate-164935ac80983300"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 226 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L226)

<a id="gate-abd16870e10a3525"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 395 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L395)

<a id="gate-9a91070f2ecf4a91"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 536 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L536)

<a id="gate-336b01e9f6374169"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 638 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L638)

<a id="gate-7a9cc05e3f1a24ba"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 781 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L781)

<a id="gate-b85bb6e9ce6361c6"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 884 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L884)

<a id="gate-becfaff6b9d0ab78"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 988 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L988)

<a id="gate-e09036c2d73d5f3c"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 1076 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1076)

<a id="gate-2e9a0daffb85f1e0"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 191 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L191)

<a id="gate-ba34d5b1cf041f8d"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 293 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L293)

<a id="gate-ccfbf40257ca7efa"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 414 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L414)

<a id="gate-abcb9be802358ce2"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 518 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L518)

<a id="gate-df012ebb7baf72d0"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 611 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L611)

<a id="gate-c2260145070aa3d6"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 754 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L754)

<a id="gate-54b4b6020794b4c0"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 852 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L852)

<a id="gate-ede10d02d8401bcc"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 951 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L951)

<a id="gate-2e2358ad4e3f89b6"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L114)

<a id="gate-952f1927660c5318"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L215)

<a id="gate-3b5cb3d85edbc785"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L232)

<a id="gate-de99022be5850320"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 403 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L403)

<a id="gate-02594a9a9d2c47d0"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 546 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L546)

<a id="gate-c88a7a45ed8d0656"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 650 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L650)

<a id="gate-62395e6d3de25a9a"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 793 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L793)

<a id="gate-9c649837562a39c1"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 896 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L896)

<a id="gate-8d4c1a3acdad3999"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1000 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1000)

<a id="gate-fcd1c136661dd8d0"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 1102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1102)

<a id="gate-375e7e76c91224db"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L114)

<a id="gate-44064684657562fe"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L215)

<a id="gate-edfaa11efc7a9601"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 225 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L225)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
