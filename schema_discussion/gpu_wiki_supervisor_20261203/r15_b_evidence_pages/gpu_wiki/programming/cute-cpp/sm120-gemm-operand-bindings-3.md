# SM120 gemm · 操作数、布局与 tile 的绑定（3）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-20a521f8ea1d49fd"></a> `SM120_Device_Gemm_e4m3t_e5m2n_f32t_tensorop_f32_group_pingpong / 128x128x128_1x1x1`。编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED)。cluster 的 M/N/K采用 1×1×1；A 元素采用 `float_e4m3_t`；累加元素采用 `float`；B 元素采用 `float_e5m2_t`；C 元素采用 `float`；计算元素采用 `float`；D 元素采用 `float`；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu，212 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L212-L226)

[返回SM120 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-d01936de9)
