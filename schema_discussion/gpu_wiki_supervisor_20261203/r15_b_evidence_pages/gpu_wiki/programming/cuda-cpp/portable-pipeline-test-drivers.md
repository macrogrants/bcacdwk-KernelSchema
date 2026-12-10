# PORTABLE pipeline · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-6acc9bbbc03efe"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_2`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L191)

<a id="test-06309614230e8f"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_3`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L200)

<a id="test-36d21cf4177ea0"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_4`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L209)

<a id="test-78744356a6e174"></a> **`SM90_Verify_OrderedSequence, Depth_2_Length_5`**。测试体实际使用的元素/中间表示为 `uint32_t`；使用的专门测试/构造类型为 `Testbed`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L218)

[返回PORTABLE pipeline 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
