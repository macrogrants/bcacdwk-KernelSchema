# SM100 primitives · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-b9ff8d40df0ad59"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_NOSPLIT, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 228 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/tma_cta_group2_nosplit.cuh#L228)

<a id="pred-fa3f87800f750f1"></a> `KernelTemplate`。此特化执行编译期谓词 `V_HAVE_ROPE ? (D_NOPE + D_ROPE == D_V) : (D_NOPE == D_V)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 43 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L43)

[返回SM100 primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-b41b573db)
