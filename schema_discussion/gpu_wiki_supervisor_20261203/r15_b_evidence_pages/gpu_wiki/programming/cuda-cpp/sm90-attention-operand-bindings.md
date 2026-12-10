# SM90 attention · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-1e464fbae585f451"></a> `FlashAttnBwdSm90`。目标架构采用 `typename CollectiveMainloop::ArchTag`；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [flash_bwd_kernel_sm90.h，40 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm90.h#L40-L41)

<a id="binding-59bf8df204e04e6b"></a> `FlashAttnFwdSm90`。目标架构采用 `typename CollectiveMainloop::ArchTag`；cluster 形状采用 `typename CollectiveMainloop::ClusterShape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [flash_fwd_kernel_sm90.h，58 行起](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm90.h#L58-L59)

[返回SM90 attention 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-28819e579)
