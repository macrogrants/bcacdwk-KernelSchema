# cvt · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-cvt-f32-f16-5b466f1"></a> **`cvt.f32.f16`**。数值转换受输入、输出格式及舍入/饱和限定。格式字段按拼写次序为 f32, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L275)

<a id="form-cvt-pack-sat-s4-s32-b32-e1064f2"></a> **`cvt.pack.sat.s4.s32.b32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s4, s32, b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4811)

<a id="form-cvt-pack-sat-s8-s32-b32-c962ead"></a> **`cvt.pack.sat.s8.s32.b32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s8, s32, b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1218)

<a id="form-cvt-pack-sat-u4-s32-b32-09af528"></a> **`cvt.pack.sat.u4.s32.b32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 u4, s32, b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4882)

<a id="form-cvt-pack-sat-u8-s32-b32-735b84e"></a> **`cvt.pack.sat.u8.s32.b32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 u8, s32, b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1341)

<a id="form-cvt-rn-bf16-f32-e09c45d"></a> **`cvt.rn.bf16.f32`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 bf16, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/bfloat16.h#L120)

<a id="form-cvt-rn-bf16x2-e2m1x2-22803ca"></a> **`cvt.rn.bf16x2.e2m1x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 bf16x2, e2m1x2。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L790)

<a id="form-cvt-rn-bf16x2-e4m3x2-8f05c73"></a> **`cvt.rn.bf16x2.e4m3x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 bf16x2, e4m3x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1826)

<a id="form-cvt-rn-bf16x2-f32-439f117"></a> **`cvt.rn.bf16x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 bf16x2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1087)

<a id="form-cvt-rn-bf16x2-ue8m0x2-9fb988a"></a> **`cvt.rn.bf16x2.ue8m0x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 bf16x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L1205)

<a id="form-cvt-rn-f16x2-e2m1x2-da7e0f0"></a> **`cvt.rn.f16x2.e2m1x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 f16x2, e2m1x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4236)

<a id="form-cvt-rn-f16x2-e2m3x2-38dbf05"></a> **`cvt.rn.f16x2.e2m3x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 f16x2, e2m3x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2497)

<a id="form-cvt-rn-f16x2-e3m2x2-85e6010"></a> **`cvt.rn.f16x2.e3m2x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 f16x2, e3m2x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2607)

<a id="form-cvt-rn-f16x2-e4m3x2-ae100cb"></a> **`cvt.rn.f16x2.e4m3x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 f16x2, e4m3x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L463)

<a id="form-cvt-rn-f16x2-e5m2x2-77ce6f1"></a> **`cvt.rn.f16x2.e5m2x2`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 f16x2, e5m2x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L678)

<a id="form-cvt-rn-relu-bf16x2-f32-2534f52"></a> **`cvt.rn.relu.bf16x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 bf16x2, f32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/utils.cuh#L45)

<a id="form-cvt-rn-relu-f16x2-f32-588d1d9"></a> **`cvt.rn.relu.f16x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 f16x2, f32。 [定版拼写位置](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L74)

<a id="form-cvt-rn-satfinite-bf16x2-f32-d63da46"></a> **`cvt.rn.satfinite.bf16x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 bf16x2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1112)

<a id="form-cvt-rn-satfinite-e2m1x2-f32-5a827b8"></a> **`cvt.rn.satfinite.e2m1x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 e2m1x2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4457)

<a id="form-cvt-rn-satfinite-e2m3x2-f32-25da476"></a> **`cvt.rn.satfinite.e2m3x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 e2m3x2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2448)

<a id="form-cvt-rn-satfinite-e3m2x2-f32-f067c89"></a> **`cvt.rn.satfinite.e3m2x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 e3m2x2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2557)

<a id="form-cvt-rn-satfinite-e4m3x2-f16x2-bf0152e"></a> **`cvt.rn.satfinite.e4m3x2.f16x2`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 e4m3x2, f16x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L449)

<a id="form-cvt-rn-satfinite-e4m3x2-f32-9a0fd31"></a> **`cvt.rn.satfinite.e4m3x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 e4m3x2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L435)

<a id="form-cvt-rn-satfinite-e5m2x2-f16x2-a2610a4"></a> **`cvt.rn.satfinite.e5m2x2.f16x2`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 e5m2x2, f16x2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L664)

<a id="form-cvt-rn-satfinite-e5m2x2-f32-5ae40e4"></a> **`cvt.rn.satfinite.e5m2x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 最近偶数；格式字段按拼写次序为 e5m2x2, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L650)

<a id="form-cvt-rn-tf32-f32-7c35dad"></a> **`cvt.rn.tf32.f32`**。数值转换受输入、输出格式及舍入/饱和限定。舍入模式为 最近偶数；格式字段按拼写次序为 tf32, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L640)

<a id="form-cvt-rni-sat-s8-f16-7d53d8b"></a> **`cvt.rni.sat.s8.f16`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s8, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L289)

<a id="form-cvt-rni-sat-s8-f32-f2d75ec"></a> **`cvt.rni.sat.s8.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s8, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L161)

<a id="form-cvt-rni-sat-u8-f32-eda2068"></a> **`cvt.rni.sat.u8.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 u8, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L221)

<a id="form-cvt-rp-satfinite-ue8m0x2-f32-a9955e0"></a> **`cvt.rp.satfinite.ue8m0x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 向正无穷；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L1172)

<a id="form-cvt-rs-f16x2-f32-bec7d65"></a> **`cvt.rs.f16x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。格式字段按拼写次序为 f16x2, f32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L219)

<a id="form-cvt-rs-satfinite-e4m3x4-f32-ce1c6dd"></a> **`cvt.rs.satfinite.e4m3x4.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 e4m3x4, f32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/conversion.cuh#L386)

<a id="form-cvt-rz-satfinite-ue8m0x2-f32-e2433fc"></a> **`cvt.rz.satfinite.ue8m0x2.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；舍入模式为 向零；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2370)

<a id="form-cvt-rzi-sat-s8-f32-f3fce37"></a> **`cvt.rzi.sat.s8.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 s8, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L191)

<a id="form-cvt-rzi-sat-u8-f32-217317e"></a> **`cvt.rzi.sat.u8.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 u8, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L251)

<a id="form-cvt-sat-f32-f32-040c374"></a> **`cvt.sat.f32.f32`**。数值转换受输入、输出格式及舍入/饱和限定。启用该变体的饱和规则；格式字段按拼写次序为 f32, f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L291)

<a id="form-cvt-u16-u32-cf632dd"></a> **`cvt.u16.u32`**。数值转换受输入、输出格式及舍入/饱和限定。格式字段按拼写次序为 u16, u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L358)

<a id="form-cvt-u16-u8-f6bdd5c"></a> **`cvt.u16.u8`**。数值转换受输入、输出格式及舍入/饱和限定。格式字段按拼写次序为 u16, u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_load.cuh#L118)

<a id="form-cvt-u64-u32-95c933d"></a> **`cvt.u64.u32`**。数值转换受输入、输出格式及舍入/饱和限定。格式字段按拼写次序为 u64, u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_desc.hpp#L368)

<a id="form-cvt-u8-u16-1806bb4"></a> **`cvt.u8.u16`**。数值转换受输入、输出格式及舍入/饱和限定。格式字段按拼写次序为 u8, u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L97)

[返回cvt 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
