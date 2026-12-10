# PORTABLE · 算法实参和分发对象（18）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-23d69356a0ac117"></a> `TensorEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L77)

<a id="operand-506a325a22cf292"></a> `TensorEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L194)

<a id="operand-a8be9024058917f"></a> `TensorEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L195)

<a id="operand-81545bc8296b52c"></a> `TensorFill`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L68)

<a id="operand-952c4af6558fe3b"></a> `TensorFill`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L68)

<a id="operand-8038d035b7c9270"></a> `TensorFillRandomGaussian`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L361)

<a id="operand-62ae5f40c16fda0"></a> `TensorFillRandomGaussian`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L361)

<a id="operand-f99491f3d62438d"></a> `TensorFillRandomUniform`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L261)

<a id="operand-89e7df69efbd9a6"></a> `TensorFillRandomUniform`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L261)

<a id="operand-e39ada031383444"></a> `TensorFillSequential`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L79)

<a id="operand-fb6d86e9baee387"></a> `TensorFillSequential`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `dst`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.hpp#L79)

<a id="operand-b0af0950c508161"></a> `TensorFind`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L595)

<a id="operand-e6c1334e76e779b"></a> `TensorFind`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L402)

<a id="operand-540c9824099a48a"></a> `TensorFind`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L595)

<a id="operand-3f0f111c7ad426b"></a> `TensorFuncBinaryOp`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L84)

<a id="operand-7878964a3418b73"></a> `TensorFuncBinaryOp`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L85)

<a id="operand-4f5b96f681be01b"></a> `TensorFuncBinaryOp`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L86)

<a id="operand-173a086ec789b6c"></a> `TensorFuncBinaryOp`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L84)

<a id="operand-4786a642a5da579"></a> `TensorFuncBinaryOp`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L85)

<a id="operand-2c391c78e442d59"></a> `TensorFuncBinaryOp`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L86)

<a id="operand-e3f08ccd7eb36f4"></a> `TensorGreatestError`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L320)

<a id="operand-76578d717ff8b1f"></a> `TensorGreatestError`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L321)

<a id="operand-5077fc19c1d3fd0"></a> `TensorGreatestError`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L320)

<a id="operand-ce8226db75c6621"></a> `TensorGreatestError`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L321)

<a id="operand-8f857ac775acb6f"></a> `TensorGreatestErrorFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L73)

<a id="operand-0d0bd55dabdf6f8"></a> `TensorGreatestErrorFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L74)

<a id="operand-92e051891450495"></a> `TensorGreatestErrorFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L73)

<a id="operand-68a5d9d8c15232b"></a> `TensorGreatestErrorFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L74)

<a id="operand-3a96e35a1770dad"></a> `TensorHash`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L541)



<a id="operand-ae0cd123d0c7fe3"></a> `TensorHash`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L541)



<a id="operand-60c2f1005a792d4"></a> `TensorMRE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L295)

<a id="operand-68196bc74002f7d"></a> `TensorMRE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L296)

<a id="operand-d3ccb01c206f339"></a> `TensorMRE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L295)

<a id="operand-aa8c7d1c5b4e313"></a> `TensorMRE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L296)

<a id="operand-6f863238a672ca3"></a> `TensorMREFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L112)

<a id="operand-5ba306f3dda5ef1"></a> `TensorMREFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L113)

<a id="operand-f0028cf0cf0b000"></a> `TensorMREFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L112)

<a id="operand-7a23342a2c47689"></a> `TensorMREFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L113)

<a id="operand-5c45f0df0115315"></a> `TensorMSE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L270)

<a id="operand-b43ff2e45cdb4ab"></a> `TensorMSE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L271)

<a id="operand-fe671e3bb3c184f"></a> `TensorMSE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L270)

<a id="operand-5d214dfb03f78f4"></a> `TensorMSE`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L271)

<a id="operand-8d3fc61d64a1e0f"></a> `TensorMSEFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L152)

<a id="operand-632c84e5e4d5378"></a> `TensorMSEFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L153)

<a id="operand-999977149424718"></a> `TensorMSEFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L152)

<a id="operand-9986d3bdbe20e3c"></a> `TensorMSEFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L153)

<a id="operand-62bf86f6b4e03fa"></a> `TensorModulus`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L303)

<a id="operand-5bb7404c92056bc"></a> `TensorModulus`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L304)

<a id="operand-ba40435ccaebe7c"></a> `TensorModulus`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L305)

<a id="operand-90493f8e91ef8f5"></a> `TensorModulus`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L331)

<a id="operand-0b6e3182ba1d3f8"></a> `TensorModulus`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L332)

<a id="operand-0eb33df70b7d8ce"></a> `TensorModulus`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L303)

<a id="operand-201232ce8a56bfd"></a> `TensorModulus`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L304)

<a id="operand-a5b2416ca338a79"></a> `TensorModulus`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L305)

<a id="operand-20b40aaf9a495ea"></a> `TensorModulus`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L331)

<a id="operand-30ce5477442181d"></a> `TensorModulus`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L332)

<a id="operand-015a0353563e04c"></a> `TensorMul`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L210)

<a id="operand-bd376955d396ad4"></a> `TensorMul`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L211)

<a id="operand-49e6c9bf01b897c"></a> `TensorMul`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L212)

<a id="operand-0a5bc7a15170b2d"></a> `TensorMul`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L238)

<a id="operand-618aa3435f8af33"></a> `TensorMul`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L239)

<a id="operand-08c22721c232060"></a> `TensorMul`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L210)

<a id="operand-a7c9b29b7c8e4f1"></a> `TensorMul`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L211)

<a id="operand-b94a49294640a97"></a> `TensorMul`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L212)

<a id="operand-fc01e09cdcc96ca"></a> `TensorMul`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L238)

<a id="operand-c73f9ef9727062c"></a> `TensorMul`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L239)

<a id="operand-b878fa5dce3660a"></a> `TensorNorm`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L155)

<a id="operand-06a38f0a8abf01e"></a> `TensorNorm`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L155)

<a id="operand-bf79ea0f6e70598"></a> `TensorNormDiff`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L189)

<a id="operand-f0a557671e9bc79"></a> `TensorNormDiff`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L190)

<a id="operand-004ba10cdedc71f"></a> `TensorNormDiff`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L189)

<a id="operand-2dc3d39b5d36cf8"></a> `TensorNormDiff`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L190)

<a id="operand-c54e5e473317959"></a> `TensorNotEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L483)

<a id="operand-c7368730d25bff7"></a> `TensorNotEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L484)

<a id="operand-c379043b1bb429d"></a> `TensorNotEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L290)

<a id="operand-d1746bdea53cbd3"></a> `TensorNotEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L291)

<a id="operand-279cac551dea471"></a> `TensorNotEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L483)

<a id="operand-ea44f6e68dcca6d"></a> `TensorNotEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L484)

<a id="operand-34ecdd33c4ead47"></a> `TensorRelativeErrorMetric`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/error_metrics.h#L52)

<a id="operand-b2cefbd8988f734"></a> `TensorRelativeErrorMetric`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/error_metrics.h#L53)

<a id="operand-b6bf0c949c6ac3d"></a> `TensorRelativeErrorMetric`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/error_metrics.h#L52)

<a id="operand-96405502d3a6777"></a> `TensorRelativeErrorMetric`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/error_metrics.h#L53)

<a id="operand-42a4e9656b1aa05"></a> `TensorRelativelyEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L410)

<a id="operand-b1dfe17b65a191a"></a> `TensorRelativelyEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L411)

<a id="operand-77fcbbdc6e61dc9"></a> `TensorRelativelyEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L217)

<a id="operand-1cd5e2199ece119"></a> `TensorRelativelyEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L218)

<a id="operand-5cc0e3e19dd7474"></a> `TensorRelativelyEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L410)

<a id="operand-3357382374aeb3d"></a> `TensorRelativelyEquals`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L411)

<a id="operand-630bd36b68acbb8"></a> `TensorRelativelyEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L233)

<a id="operand-4ddfaf97a34f31e"></a> `TensorRelativelyEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L234)

<a id="operand-9b1600bee650b96"></a> `TensorRelativelyEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L115)

<a id="operand-bb052b58b0958e3"></a> `TensorRelativelyEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L116)

<a id="operand-43812cfc6ef98cc"></a> `TensorRelativelyEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L233)

<a id="operand-bbd25f19b42fdb4"></a> `TensorRelativelyEqualsFunc`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L234)

<a id="operand-06cdacd0feee6fd"></a> `TensorSub`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L161)

<a id="operand-1b7e042dfa5334f"></a> `TensorSub`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L162)

<a id="operand-5eb8d9327bf7a32"></a> `TensorSub`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L163)

<a id="operand-484bad1754ffa2d"></a> `TensorSub`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L191)

<a id="operand-2d571e9c4d3ade3"></a> `TensorSub`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L192)

<a id="operand-aa7a6fba53bac47"></a> `TensorSub`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L161)

<a id="operand-55e8f1cb73206e9"></a> `TensorSub`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L162)

<a id="operand-566274e530e8672"></a> `TensorSub`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementB, LayoutB`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L163)

<a id="operand-3fa2493316e1bb1"></a> `TensorSub`。将存储表示、布局与可访问边界组合成张量视图。实参 `ElementD, LayoutD`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L191)

<a id="operand-8469306ee95480e"></a> `TensorSub`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L192)

<a id="operand-b554bc5b5e743de"></a> `TensorSum`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L119)

<a id="operand-7124948d2cccde7"></a> `TensorSum`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L119)

<a id="operand-1f41cb2e2cbfd21"></a> `TensorSumSq`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L137)

<a id="operand-1a6347fbaf7b249"></a> `TensorSumSq`。将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_reduce.h#L137)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
