# SM80 attention · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-e55df5da54e8fce3"></a> `FlashAttnBwdSm80`。目标架构采用 `typename CollectiveMainloop::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_bwd_kernel_sm80.h，36 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L36)

<a id="binding-ecafb15819ca7d8d"></a> `FlashAttnFwdSm80`。目标架构采用 `typename CollectiveMainloop::ArchTag`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [flash_fwd_kernel_sm80.h，47 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L47)

[返回SM80 attention 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-dee710a99)
