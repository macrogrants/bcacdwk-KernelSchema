# PORTABLE · 输入与测试条件（31）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-108728fff5732"></a> `CreateConvOperator3x`。断言要求 （`isinstance(triple, tuple)`） 或 （`isinstance(triple, list)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1132)

<a id="rule-67c833efe8c9c"></a> `CreateConvOperator3x`。断言要求 （`isinstance(triple, tuple)`） 或 （`isinstance(triple, list)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1132)

<a id="rule-a80a7d2338644"></a> `CreateConvOperator3x`。分支 `非（spatial_dimensionality is None）`。断言要求 `spatial_dimensionality` 等于 `dim`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1148)

<a id="rule-54bf516842aae"></a> `CreateConvOperator3x`。分支 `非（spatial_dimensionality is None）`。断言要求 `spatial_dimensionality` 等于 `dim`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1148)

<a id="rule-30234e2bde15c"></a> `CreateConvOperator3x`。分支 `非（spatial_dimensionality is None）`。断言要求 `spatial_dimensionality` 等于 `dim`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1148)

<a id="rule-d54d41da526f4"></a> `CreateConvOperator3x`。分支 `非（spatial_dimensionality is None）`。断言要求 `spatial_dimensionality` 等于 `dim`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1148)

<a id="rule-0825f2a130946"></a> `CreateConvOperator3x`。分支 `非（spatial_dimensionality is None）`。断言要求 `spatial_dimensionality` 等于 `dim`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1155)

<a id="rule-33bcdfab1280f"></a> `CreateConvOperator3x`。分支 `非（spatial_dimensionality is None）`。断言要求 `spatial_dimensionality` 等于 `dim`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1148)

<a id="rule-69d3b172b5bca"></a> `CreateConvOperator3x`。分支 `非（spatial_dimensionality is None）`。断言要求 `spatial_dimensionality` 等于 `dim`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1148)

<a id="rule-ac0b4b3d18360"></a> `CreateConvOperator3x.input_and_output_layouts`。分支 `非（spatial_dim == 1）；非（spatial_dim == 2）；非（spatial_dim == 3）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1170)

<a id="rule-f091735087e93"></a> `CreateConvOperator3x.input_and_output_layouts`。分支 `非（spatial_dim == 1）；非（spatial_dim == 2）；非（spatial_dim == 3）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1170)

<a id="rule-e973882b25dd0"></a> `CreateConvOperator3x.input_and_output_layouts`。分支 `非（spatial_dim == 1）；非（spatial_dim == 2）；非（spatial_dim == 3）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1170)

<a id="rule-2d811fff47bc4"></a> `CreateConvOperator3x.input_and_output_layouts`。分支 `非（spatial_dim == 1）；非（spatial_dim == 2）；非（spatial_dim == 3）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1170)

<a id="rule-d7522761c4b8a"></a> `CreateConvOperator3x.input_and_output_layouts`。分支 `非（spatial_dim == 1）；非（spatial_dim == 2）；非（spatial_dim == 3）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1177)

<a id="rule-f1a7a1c2fac7e"></a> `CreateConvOperator3x.input_and_output_layouts`。分支 `非（spatial_dim == 1）；非（spatial_dim == 2）；非（spatial_dim == 3）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1170)

<a id="rule-92c4c742e4257"></a> `CreateConvOperator3x.input_and_output_layouts`。分支 `非（spatial_dim == 1）；非（spatial_dim == 2）；非（spatial_dim == 3）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1170)

<a id="rule-ab27c8ef538c8"></a> `CreateGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L194)

<a id="rule-5c48fcf3bebbf"></a> `CreateGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L194)

<a id="rule-1683a2d46e873"></a> `CreateGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L194)

<a id="rule-55158b4d1aea9"></a> `CreateGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L194)

<a id="rule-281a443da0eee"></a> `CreateGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L189)

<a id="rule-243434fe637b9"></a> `CreateGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L194)

<a id="rule-4d23462f63e1a"></a> `CreateGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L194)

<a id="rule-3ea1ca5058ac4"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。断言要求 `is_block_scaled(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L226)

<a id="rule-f76dc3b4d4121"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。断言要求 `is_block_scaled(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L226)

<a id="rule-acf0f554e4b4d"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。断言要求 `is_block_scaled(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L226)

<a id="rule-664f5c02edeab"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。断言要求 `is_block_scaled(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L226)

<a id="rule-49506808ea1c6"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。断言要求 `is_block_scaled(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L220)

<a id="rule-8129c4cb906c6"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。断言要求 `is_block_scaled(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L226)

<a id="rule-32d5c0ab9cf18"></a> `CreateGemmUniversal3xOperator`。分支 `'sf_type' in data_type`。断言要求 `is_block_scaled(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L226)

<a id="rule-36ecbd55f256e"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `is_blockwise(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L233)

<a id="rule-0560038a23f3f"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `is_blockwise(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L233)

<a id="rule-f04a5e0906f9a"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `is_blockwise(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L233)

<a id="rule-3bab8403424bc"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `is_blockwise(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L233)

<a id="rule-01b46dea5fbd5"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `is_blockwise(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L233)

<a id="rule-a7771ddc7b554"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `is_blockwise(gemm_kind)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L233)

<a id="rule-6aeede48ac4fc"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `len(tile_description.explicit_vector_sizes)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L229)

<a id="rule-e5871cdf32356"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `len(tile_description.explicit_vector_sizes)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L229)

<a id="rule-ae929fca4c812"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `len(tile_description.explicit_vector_sizes)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L229)

<a id="rule-e1c33929bf434"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `len(tile_description.explicit_vector_sizes)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L229)

<a id="rule-6a6dd5f5eae6b"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `len(tile_description.explicit_vector_sizes)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L229)

<a id="rule-b6793e8e8b5f4"></a> `CreateGemmUniversal3xOperator`。分支 `tile_description.explicit_vector_sizes != None`。断言要求 `len(tile_description.explicit_vector_sizes)` 等于 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L229)

<a id="rule-10c5ed8543f31"></a> `CreateGemmUniversal3xOperator`。分支 `非（tile_description.explicit_vector_sizes != None）`。断言要求 以下条件不成立（`is_blockwise(gemm_kind)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L235)

<a id="rule-1a391c52d5151"></a> `CreateGemmUniversal3xOperator`。分支 `非（tile_description.explicit_vector_sizes != None）`。断言要求 以下条件不成立（`is_blockwise(gemm_kind)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L235)

<a id="rule-9774ffd8dd380"></a> `CreateGemmUniversal3xOperator`。分支 `非（tile_description.explicit_vector_sizes != None）`。断言要求 以下条件不成立（`is_blockwise(gemm_kind)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L235)

<a id="rule-317fbfa4ddeb1"></a> `CreateGemmUniversal3xOperator`。分支 `非（tile_description.explicit_vector_sizes != None）`。断言要求 以下条件不成立（`is_blockwise(gemm_kind)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L235)

<a id="rule-78fe6e8573d71"></a> `CreateGemmUniversal3xOperator`。分支 `非（tile_description.explicit_vector_sizes != None）`。断言要求 以下条件不成立（`is_blockwise(gemm_kind)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L235)

<a id="rule-faa97b2fca0a1"></a> `CreateGemmUniversal3xOperator`。分支 `非（tile_description.explicit_vector_sizes != None）`。断言要求 以下条件不成立（`is_blockwise(gemm_kind)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L235)

<a id="rule-280318a448892"></a> `CreateSparseGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L284)

<a id="rule-a2eaf77d3007b"></a> `CreateSparseGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L284)

<a id="rule-65d67a50b71df"></a> `CreateSparseGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L284)

<a id="rule-3b158c9ed3c6b"></a> `CreateSparseGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L284)

<a id="rule-4c3826234a802"></a> `CreateSparseGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L269)

<a id="rule-715cad543aa94"></a> `CreateSparseGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L284)

<a id="rule-54bf4f266d9b2"></a> `CreateSparseGemmUniversal3xOperator`。断言要求 `len(s)` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L284)

<a id="rule-640769c2b09c0"></a> `CuTeDSLBackend.__post_init__`。分支 `self.grad_kv_storage_dtype is not None`。断言要求 `self.backward`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L236)

<a id="rule-3f49c05ba91d7"></a> `CudaManifest.validate_policy`。抛出 `ValueError` 的分支条件为 `policy` 不等于 `POLICY`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/cuda_manifest.py#L100)

<a id="rule-ecf1bab9d9ff7"></a> `CudaRTLibrary.__init__`。分支 `so_file is None`。断言要求 `so_file` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/cuda_ipc.py#L125)

<a id="rule-8bc79e0adbe2b"></a> `ENV.env_cuda_cflags`。分支 `cls.enable_persist_kv_g2s()`。断言要求 `cls.enable_persist_q_g2s()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L311)

<a id="rule-04dbc1ab71463"></a> `ENV.env_cuda_cflags`。分支 `cls.enable_persist_kv_g2s()；cls.enable_qkv_smem_share()`。断言要求 `cls.enable_persist_q_s2r()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L315)

<a id="rule-d7a6df883675c"></a> `ENV.env_cuda_cflags`。分支 `非（cls.enable_persist_kv_g2s()）`。断言要求 以下条件不成立（`all((cls.enable_persist_q_s2r(), cls.enable_persist_q_g2s()))`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L320)

<a id="rule-13a8661bcfed5"></a> `ENV.env_cuda_cflags`。分支 `非（cls.enable_persist_kv_g2s()）`。断言要求 以下条件不成立（`all((cls.enable_qkv_smem_share(), cls.enable_persist_kv_g2s()))`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L324)

<a id="rule-04bebb3f58928"></a> `ENV.env_cuda_cflags`。分支 `非（cls.enable_persist_kv_g2s()）`。断言要求 以下条件不成立（`all((cls.enable_qkv_smem_share(), cls.enable_persist_q_g2s()))`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L322)

<a id="rule-cd3c22231c0e6"></a> `ENV.get_build_arch_list`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L197)

<a id="rule-375310548c892"></a> `ENV.get_device_capability`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L387)

<a id="rule-69e48dcf09489"></a> `EVTTestBed.verify`。断言要求 `torch.equal(epilogue_args[result].flatten(), ref.flatten())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/evt/utils/evt_testbed.py#L188)

<a id="rule-0a452de3d9b5c"></a> `EVTTestBed.verify`。断言要求 `torch.equal(epilogue_args[result].flatten(), ref.masked_fill(torch.isnan(ref), float('inf')).flatten())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/evt/utils/evt_testbed.py#L188)

<a id="rule-372c180e419cb"></a> `EVTTestBed.verify`。断言要求 `torch.equal(epilogue_args[result].flatten(), ref.masked_fill(torch.isnan(ref), float('inf')).flatten())`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/evt/utils/evt_testbed.py#L188)

<a id="rule-4d9f9cf180c69"></a> `EmitConv3xInstance.emit`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`hasattr(operation, 'is_3x')`）） 或 （以下条件不成立（`operation.is_3x`））。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3x_emitter.py#L176)

<a id="rule-0c6075fbd21f9"></a> `EmitConv3xInstance.emit`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`hasattr(operation, 'is_3x')`）） 或 （以下条件不成立（`operation.is_3x`））。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/conv3x_emitter.py#L162)

<a id="rule-b37464c0e0033"></a> `EmitConv3xInstance.emit`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`hasattr(operation, 'is_3x')`）） 或 （以下条件不成立（`operation.is_3x`））。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3x_emitter.py#L176)

<a id="rule-ab58d55b4ed43"></a> `EpilogueMoeFusedFinalize::operator()`。测试失败的条件是该谓词不成立：`epi_tile_m % mma_tile_m == 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L198)

<a id="rule-f4adf56c9bf30"></a> `EpilogueMoeFusedFinalize::operator()`。测试失败的条件是该谓词不成立：`mma_tile_n % epi_tile_n == 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L199)

<a id="rule-43d60aa73b151"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed_planar_complex.h#L355)

<a id="rule-e9b323ee691cf"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed_planar_complex.h#L355)

<a id="rule-bdd7e8098fc4e"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed.h#L321)

<a id="rule-e7f693716f8dd"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed.h#L321)

<a id="rule-f2b3caf3567ec"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L355)

<a id="rule-aefd593800266"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L389)

<a id="rule-1de2eda4966d1"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L355)

<a id="rule-ee34a0858730a"></a> 测试要求 `false` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L389)

<a id="rule-e24f1db29b6ae"></a> `FFPAAttnMeta.fallback`。断言要求 `D` 等于 `D_k`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L485)

<a id="rule-d681b2229ea92"></a> `FFPAAttnMeta.fallback`。断言要求 `key.dim()` 等于 `4`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L482)

<a id="rule-516fc5a7d189a"></a> `FFPAAttnMeta.fallback`。断言要求 `query.dim()` 等于 `4`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L481)

<a id="rule-807137cc257c7"></a> `FFPAAttnMeta.fallback`。返回 `True` 的分支条件为 `self.forward_meta.name` 等于 `'sdpa'`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L494)

<a id="rule-d6ca3858c3b76"></a> `FP8BlockScaleMoe.call_moe`。断言要求 以下条件不成立（`torch.isnan(hidden_states_fp8.float()).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1239)

<a id="rule-72aaa66abc8f8"></a> `FP8BlockScaleMoe.quantize_inputs.to_float8_blockwise`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1016)

<a id="rule-e3497f0c4c5b5"></a> `FP8BlockScaleMoe.quantize_inputs.to_float8_blockwise`。断言要求 `x.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1014)

<a id="rule-d97ef0181a1bd"></a> `FP8BlockScaleMoe.quantize_weights`。断言要求 `intermediate_size_factor` 属于 `(1, 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L953)

<a id="rule-80c064342abad"></a> 入口要求 `x.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L206)

<a id="rule-fc9e23fa88d55"></a> 入口要求 `x.scalar_type() == st` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L204)

<a id="rule-9ea923a55cc82"></a> `FusedAddRMSNormKernel.__init__`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L103)

<a id="rule-d31ec7a0dcc01"></a> `FusedAddRMSNormKernel._compute_cluster_n`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L122)

<a id="rule-a9b64afee9ccb"></a> `FusedAddRMSNormQuantKernel.__init__`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L475)

<a id="rule-f749584acbca7"></a> `GemmArguments`。抛出 `Exception` 的分支条件为 （`operation.swizzling_functor` 等于 `SwizzlingFunctor.StreamK`） 且 （`operation.api` 等于 `ApiVersion.v3x`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L657)

<a id="rule-c9b4f8a7c09f5"></a> `GemmArguments`。抛出 `Exception` 的分支条件为 （`operation.swizzling_functor` 等于 `SwizzlingFunctor.StreamK`） 且 （`operation.api` 等于 `ApiVersion.v3x`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L662)

<a id="rule-139b5f1f29d7b"></a> `GemmArguments`。抛出 `Exception` 的分支条件为 （`operation.swizzling_functor` 等于 `SwizzlingFunctor.StreamK`） 且 （`operation.api` 等于 `ApiVersion.v3x`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L662)

<a id="rule-b127e05bc7831"></a> `GemmArguments2x.__init__`。抛出 `Exception` 的分支条件为 `operation.C.layout` 属于 `[LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L184)

<a id="rule-7a2ab7a892a9b"></a> `GemmArguments2x.__init__`。抛出 `Exception` 的分支条件为 `operation.C.layout` 属于 `[LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L187)

<a id="rule-02f3b7c9b1b7c"></a> `GemmArguments2x.__init__`。抛出 `Exception` 的分支条件为 `operation.C.layout` 属于 `[LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L187)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
