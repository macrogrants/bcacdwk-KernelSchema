# BLACKWELL · 配置与计算方式

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-730bdcebd339360"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `2`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L84)

<a id="contract-20622eab2a799c0"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `2`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L84)

<a id="contract-b10b132287e5ecc"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `4`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L83)

<a id="contract-782db74c3efd6e8"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `4`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L83)

<a id="contract-1db6a96ed0bfa4a"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `4`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L83)

<a id="contract-fc194ac87847027"></a> `MlaFwdRunner`。配置 `IsOrderLoadEpilogue` 在本体取 `kIsPersistent && (sizeof(Element) == sizeof(ElementOut))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L410)

<a id="contract-d855aa74ed52804"></a> `MlaFwdRunner`。配置 `IsOrderLoadEpilogue` 在本体取 `kIsPersistent && (sizeof(Element) == sizeof(ElementOut))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L401)

<a id="contract-006288905199969"></a> `MlaFwdRunner`。配置 `IsOrderLoadEpilogue` 在本体取 `kIsPersistent && (sizeof(Element) == sizeof(ElementOut))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L410)

[返回BLACKWELL 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
