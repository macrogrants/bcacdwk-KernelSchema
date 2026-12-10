# HOPPER · 参考实例与测试条件

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-04c069059cab34e"></a> `EfficienctMultiHeadAttention.__init__`。测试断言要求 `embed_size % num_heads` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_torch_compile_and_export.py#L9)

<a id="operand-37549e772cc93cd"></a> `test_compile_and_package_model`。测试断言要求 `torch.equal(expected, out)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_torch_compile_and_export.py#L73)

<a id="operand-3d55145064af161"></a> `test_export_model`。测试断言要求 `torch.equal(expected, got)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_torch_compile_and_export.py#L53)

<a id="operand-883adc26a877381"></a> `test_export_model`。测试断言要求 `torch.equal(loss, loss_2)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_torch_compile_and_export.py#L58)

[返回HOPPER 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-294a2096a)
