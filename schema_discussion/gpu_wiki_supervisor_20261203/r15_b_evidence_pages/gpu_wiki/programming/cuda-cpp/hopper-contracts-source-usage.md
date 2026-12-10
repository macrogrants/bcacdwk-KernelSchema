# HOPPER · 返回与资源条件

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-893b3ec8bd920f"></a> `gflops`。`gflops` 将 `gflop / runtime_s` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/gemm_with_weight_prefetch_commandline.hpp#L94)

<a id="site-e58dae09587bec"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{64, 64, false, false}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L19)

<a id="site-00b703c311666f"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{128, 96, true, false}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L21)

<a id="site-70e07c5dd9f083"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{192, use_blockN_128 ? 128 : 192, use_blockN_128, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L25)

<a id="site-e51ca030d4b030"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{192, is_local &#124;&#124; paged_kv_non_TMA ? 128 : 144, false, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L30)

<a id="site-dd71bd8ebf0f40"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{128, use_blockN_128 ? 128 : 176, true, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L33)

<a id="site-3fb44a06670670"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{128, paged_kv_non_TMA &#124;&#124; is_local ? 96 : (headdim_v <= 128 ? 128 : 112), true, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L37)

<a id="site-4bbbe35f9d1b2f"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{128, is_local ? 64 : 80, true, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L39)

<a id="site-0237471c638e78"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{192, 160, true, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L43)

<a id="site-36025904f45b7f"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{192, 128, true, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L45)

<a id="site-5d479cd76abab6"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{128, paged_kv_non_TMA ? 160 : (v_colmajor &#124;&#124; (softcap && is_local) ? 192 : 224), true, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L47)

<a id="site-0e8e6536442563"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{128, (paged_kv_non_TMA &#124;&#124; softcap) && is_local ? 128 : 160, true, true}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L49)

<a id="site-55defb97f883e8"></a> `tile_size_fwd_sm90`。`tile_size_fwd_sm90` 将 `{128, is_local ? 64 : 128, true, !paged_kv_non_TMA}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L51)

<a id="site-bef6dd3e2f33b3"></a> `tile_size_fwd_sm8x`。`tile_size_fwd_sm8x` 将 `{128, varlen_and_split ? 80 : (is_local ? 96 : 112), 4, 1, false}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L63)

<a id="site-a3598457bb9557"></a> `tile_size_fwd_sm8x`。`tile_size_fwd_sm8x` 将 `{128, varlen_and_split &#124;&#124; is_local ? 48 : 64, 4, 1, false}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L65)

<a id="site-321ca80d3bdf77"></a> `tile_size_fwd_sm8x`。`tile_size_fwd_sm8x` 将 `{128, kBlockN_64 ? 64 : 96, 8, sm86_or_89 ? 1 : 2, !kBlockN_64}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L71)

<a id="site-972e36305c275d"></a> `tile_size_fwd_sm8x`。`tile_size_fwd_sm8x` 将 `{128, 64, 8, 2, false}` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_size.h#L77)

<a id="site-7739660f762b52"></a> `gflops`。`gflops` 将 `gflop / runtime_s` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/hopper_fp8_commandline.hpp#L138)

<a id="site-9c2052db95f9c6"></a> `gflops`。`gflops` 将 `gflop / runtime_s` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/gemm_with_weight_prefetch_commandline.hpp#L94)

<a id="site-ccfe35b0fe2b58"></a> `gflops`。`gflops` 将 `gflop / runtime_s` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/hopper_fp8_commandline.hpp#L138)

<a id="site-2f3c736c39cd93"></a> `gflops`。`gflops` 将 `gflop / runtime_s` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/hopper_fp8_commandline.hpp#L127)

<a id="site-72875559695572"></a> `gflops`。`gflops` 将 `gflop / runtime_s` 作为返回值。计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/hopper_fp8_commandline.hpp#L127)

[返回HOPPER 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-6dde68c7a)
