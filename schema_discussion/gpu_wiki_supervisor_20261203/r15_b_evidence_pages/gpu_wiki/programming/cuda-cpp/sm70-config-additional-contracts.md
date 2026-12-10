# SM70 · 配置与计算方式

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-49f59b38171062c"></a> `Epilogue`。配置 `IsEpilogueBiasSupported` 在本体取 `detail::IsThreadEpilogueOpWithBias<ThreadEpilogueOp>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L122)

<a id="contract-5ccf66332ed0c90"></a> `Epilogue`。配置 `IsEpilogueBiasSupported` 在本体取 `detail::IsThreadEpilogueOpWithBias<ThreadEpilogueOp>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L122)

<a id="contract-6885005daf7d80e"></a> `Epilogue`。配置 `IsEpilogueBiasSupported` 在本体取 `detail::IsThreadEpilogueOpWithBias<ThreadEpilogueOp>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L122)

[返回SM70 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
