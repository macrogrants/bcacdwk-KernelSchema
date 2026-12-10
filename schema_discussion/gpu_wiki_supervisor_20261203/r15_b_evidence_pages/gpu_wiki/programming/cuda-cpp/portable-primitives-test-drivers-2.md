# PORTABLE primitives · 测试驱动与形状（2）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-60071df54fe431"></a> **`uint128_t, device_arithmetic`**。参与的存储布局包括 `RowMajor`；测试体实际使用的元素/中间表示为 `uint64_t`；固定的参数 `N`=`1024`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L96)

<a id="test-c4437eb432400a"></a> **`uint128_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `uint64_t`；检查方式为 `EXPECT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L51)

[返回PORTABLE primitives 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
