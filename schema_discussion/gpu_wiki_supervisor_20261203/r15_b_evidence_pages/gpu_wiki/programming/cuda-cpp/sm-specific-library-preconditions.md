# 按真实特化定位库的少见编译错误

从报错中的模板或宏识别对应目标，按每个具体条件修改输入。各个例子给出一项会通过或会拒绝的控制，目标板计时与这些静态检查分开。

<a id="vector-io"></a>

## FlashMLA 的 SM80 和 SM100 向量读写各接收什么

SM80 的 KU_LDG_128 要求 global 地址与结果缓冲的类型分别是指针或数组，并将两个 64 位输出交给 v2.u64，合 16 B。SM100 的 KU_LDG_256 对两侧施加同样的类别检查，改由 v4.u64 产生四个 64 位结果，共 32 B；KU_STG_256 从源缓冲取四个 64 位值写 global，也同时检查源和目标类别。传一个普通 64 位标量会在宏展开处被拒。指针类型通过后还需满足实际地址对齐和可访问范围。 [SM80 读](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L133-L145) · [SM100 读](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L183-L195) · [SM100 写](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L199-L210)

<a id="mx-input-pair"></a>

## MX 混合精度允许哪几种 A/B 配对

该 CUTLASS builder 的 MX_F4F6F8 分支用 UE8M0 作为 scale。A、B 可以同时使用运行时选择的 FP4/FP6/FP8 标签；也可以两者均取编译期类型，各自在 E2M1、E2M3、E3M2、E4M3、E5M2 中选。静态 E4M3 A 配动态 FP4 B 不符合这两组选择，静态 E4M3 × E2M1 满足此项，后面仍要核布局、scale vector 和 schedule。多个父锁中同一检查可能位于 sm1xx_common 或较早的 SM100 builder。 [共用 builder 的两个分支](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L541-L578) · [早期 SM100 builder 同一条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L202-L234)

<a id="activation"></a>

## fpA/intB 分发为何拒绝 FP8 激活

在固定 FlashInfer 的 TensorRT-LLM 适配器中，半精度和 float 可通过此检查；ENABLE_BF16 打开时再允许 __nv_bfloat16，且此分支内同时定义 ENABLE_FP8 才列入 __nv_fp8_e4m3。仅开启 FP8 而 BF16 分支未启用时，实际编译走 half/float 的 else 分支。此处限制 activation，不能据此断言某个 weight 类型或当前设备已执行。 [嵌套的两个编译开关](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L58-L79)

<a id="radix"></a>

## 自定义 radix 分解能返回空字段元组吗

CUB 的 for_each_member_impl 要求 tuple 至少有一个成员，即 sizeof...(Ts) 非零。digit extractor 随后以反向下标序列访问成员，从最低有效字段向最高有效字段处理；单字段可通过非空检查，空元组在实例化时拒绝。 [CUB 聚合字段次序](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/radix_rank_sort_operations.cuh#L164-L175)

<a id="async-memory"></a>

## 异步分配的资源属性需要什么

cuda::__uninitialized_async_buffer 的属性包必须至少含一个 execution-space property。该类把属性传给类型擦除的 memory resource，并保存 stream、元素数和 alignof(T)；仅从元素类型无法决定资源可在哪个空间访问。 [资源属性与对象存储](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/uninitialized_async_buffer.h#L75-L93)

<a id="wmma-70-73"></a>

## 旧 SM70 WMMA · FP16 操作数

归档的 WMMA 模板在 FP16 乘数这一特化只允许 M×N×K 为 16×16×16、8×32×16 或 32×8×16。取 8×32×16 合法；原错误消息把中间形状印为 8×328×16，实际比较使用 N=32。这是定版 Doxygen 内嵌头的形状谓词。 [生成视图 l00073](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm70_8h_source.html#l00073)

<a id="wmma-72-70"></a>

## 旧 SM72 WMMA · 有符号 INT8 操作数

归档的 WMMA 模板在 有符号 INT8 乘数这一特化只允许 M×N×K 为 16×16×16、8×32×16 或 32×8×16。取 8×32×16 合法；原错误消息把中间形状印为 8×328×16，实际比较使用 N=32。这是定版 Doxygen 内嵌头的形状谓词。 [生成视图 l00070](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00070)

<a id="wmma-72-150"></a>

## 旧 SM72 WMMA · 无符号 INT8 操作数

归档的 WMMA 模板在 无符号 INT8 乘数这一特化只允许 M×N×K 为 16×16×16、8×32×16 或 32×8×16。取 8×32×16 合法；原错误消息把中间形状印为 8×328×16，实际比较使用 N=32。这是定版 Doxygen 内嵌头的形状谓词。 [生成视图 l00150](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00150)

[返回按真实特化定位库的少见编译错误专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
