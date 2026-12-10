# SM100 · 返回与资源条件

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-e352b942aee05c"></a> `Sm100AuxLoadImpl.get_smem_size`。`Sm100AuxLoadImpl.get_smem_size` 将 `(DataTypeSize[self.element] * stages_c * product(epilogue_tile_mn) // 8, 128)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm100_nodes.py#L91)

<a id="site-34a0c5d7c62083"></a> `Sm100AuxStoreImpl.get_smem_size`。`Sm100AuxStoreImpl.get_smem_size` 将 `(DataTypeSize[self.element] * stages_d * product(epilogue_tile_mn) // 8, 128)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm100_nodes.py#L134)

<a id="site-dca8d5c5012f9a"></a> `Sm100AuxLoadImpl.get_smem_size`。`Sm100AuxLoadImpl.get_smem_size` 将 `(DataTypeSize[self.element] * stages_c * product(epilogue_tile_mn) // 8, 128)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm100_nodes.py#L91)

<a id="site-5518a942df79da"></a> `Sm100AuxStoreImpl.get_smem_size`。`Sm100AuxStoreImpl.get_smem_size` 将 `(DataTypeSize[self.element] * stages_d * product(epilogue_tile_mn) // 8, 128)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm100_nodes.py#L134)

<a id="site-3d7439b6a0c3fe"></a> `total_tiles`。`total_tiles` 将 `params.num_blocks * params.num_heads` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/tile_scheduler.hpp#L65)

<a id="site-3a2d1a0ddcaf2c"></a> `get_current_tile_id`。`get_current_tile_id` 将 `current_tile_id` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/tile_scheduler.hpp#L72)

<a id="site-5599836c8db6ff"></a> `is_valid`。`is_valid` 将 `current_tile_id < total_tiles()` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/tile_scheduler.hpp#L86)

<a id="site-49f855a9084679"></a> `decode_tile_coord`。`decode_tile_coord` 将 `make_coord(batch_idx, v_head_idx, seq_idx, qk_head_idx)` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/tile_scheduler.hpp#L105)

<a id="site-212cbf52bf2b93"></a> `nv_bfloat162 fp8x2_to_bf16x2_with_scale`。`nv_bfloat162 fp8x2_to_bf16x2_with_scale` 将 `nv_bfloat162 { data_bf16x2.x * scale, data_bf16x2.y * scale }` 作为返回值。调用端需沿用这一返回对象的类型、作用域和单位。 [真实调用或声明](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/helpers.h#L29)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-97edc64ec)
