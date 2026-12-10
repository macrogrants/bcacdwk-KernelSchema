# SM120 · 返回与资源条件

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-92f8d274a7ccba"></a> `sm120_common.inl`。SM120 shared-memory store/load 按元素字节数和连续 mode 选择 STSM/LDSM atom。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_common.inl#L43)

<a id="site-500f14bd3d6291"></a> `qk_k_scale_selector`。`qk_k_scale_selector` 将 `0x7F` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/scale_mma.cuh#L50)

<a id="site-3875d7e0f93445"></a> `qk_k_scale_selector`。`qk_k_scale_selector` 将 `KV::scale_to_ue8m0(reinterpret_cast<const float*>(scale_base)[blk])` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/scale_mma.cuh#L52)

<a id="site-db73388935df25"></a> `qk_k_scale_selector`。`qk_k_scale_selector` 将 `scale_base[blk]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/scale_mma.cuh#L54)

<a id="site-1ba96fa65d0088"></a> `kv_scale_fp32`。`kv_scale_fp32` 将 `reinterpret_cast<const float*>(scale_base)[blk]` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/scale_mma.cuh#L61)

<a id="site-98749ed81e9d83"></a> `kv_scale_fp32`。`kv_scale_fp32` 将 `ue8m0_to_fp32(scale_base[blk])` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/scale_mma.cuh#L63)

<a id="site-4136416a9ef8ac"></a> `sm120_common.inl`。SM120 shared-memory store/load 按元素字节数和连续 mode 选择 STSM/LDSM atom。 [真实调用或声明](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_common.inl#L43)

<a id="site-0451ac4c9d731a"></a> `sm120_common.inl`。SM120 shared-memory store/load 按元素字节数和连续 mode 选择 STSM/LDSM atom。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_common.inl#L43)

[返回SM120 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-eaacab65e)
