# HOPPER · 返回值和适用条件

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-4e7ef0480bf431b"></a> `effective_bandwidth`。函数 `effective_bandwidth` 返回的量是：`gb_total` 除以 `runtime_s`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/gemm_with_weight_prefetch_commandline.hpp#L115)

<a id="contract-c6f24fc8b4c6d00"></a> `effective_bandwidth`。函数 `effective_bandwidth` 返回的量是：`gb_total` 除以 `runtime_s`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/gemm_with_weight_prefetch_commandline.hpp#L115)

<a id="contract-8258ac0769f656a"></a> `tile_size_fwd_sm8x`。函数 `tile_size_fwd_sm8x` 返回的量是：条件 `{128, sm86_or_89` 成立时选 `(append_kv ? 32 : (varlen_and_split &#124;&#124; is_local ? 48 : 64)) : (append_kv ? 48 : (varlen_and_split &#124;&#124; is_local ? 64`，否则选 `96)), 8, 1, sm86_or_89 && !append_kv}`。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L73)

<a id="contract-fd2239717efb0f8"></a> `tile_size_fwd_sm8x`。函数 `tile_size_fwd_sm8x` 返回的量是：条件 `{128, use_8_warps` 成立时选 `(varlen_and_split ? (is_local ? 96 : 112) : (is_local ? 96 : 128)) : (is_local ? 48 : 64), use_8_warps ? 8`，否则选 `4, 1, use_8_warps}`。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L68)

[返回HOPPER 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
