# SM61 epilogue · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-7565086676bb8a"></a> **`::TEST`**。

<a id="type-7565086676bb8a-f8d084"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< Shape, WarpMmaSimt, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm61.cu#L110)

<a id="type-e038ffc480400d"></a> **`::TEST`**。

<a id="type-e038ffc480400d-f8d084"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< Shape, WarpMmaSimt, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm61.cu#L110)

[返回SM61 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-bca1cfd58)
