# 接口的参数、形状和实际转调

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-5744dd484e1ed6"></a> `parse_model_shape(value)`：该函数显式返回 (name, spec)。 [benchmark_fuse_moe.py，140](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fused_moe/benchmark_fuse_moe.py#L140)

<a id="source-545d584eec6fd8"></a> 在本实现 `WarpReduce`。绑定 cub::WarpReduce（剩余模板参数见原行）。 [warp_level.rst，70](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/warp_level.rst#L70)

<a id="source-be8d7038f1c4a7"></a> 在本实现 `InternalWarpReduce`。绑定 cuda::std::conditional_t（剩余模板参数见原行）。 [warp_level.rst，94](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/warp_level.rst#L94)

<a id="source-da1b89de1593f4"></a> 入口 `get_epilogue_bias_shape(layer_info)` 转调 get_epilogue_add_bias_tp。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，105](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L105)

<a id="source-072a1eda785d42"></a> 入口 `get_epilogue_bias_shape(layer_info)` 转调 get_epilogue_add_bias_tp。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，105](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L105)

<a id="source-4834d32fccf29a"></a> 入口 `get_epilogue_bias_shape(layer_info)` 转调 get_epilogue_add_bias_tp。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，105](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L105)

<a id="source-e17f5d772b86c2"></a> `cvt_2_cutlass_shape(gemm_shape)`：该函数显式返回 val。 [helper.py，53](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L53)

<a id="source-800e5c029224ef"></a> `cvt_2_cutlass_shape(gemm_shape)`：该函数显式返回 val。 [helper.py，53](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L53)

<a id="source-32e74ccbdc5a73"></a> `cvt_2_cutlass_shape(gemm_shape)`：该函数显式返回 val。 [helper.py，53](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L53)

<a id="source-458fce143ef128"></a> 在本实现 `MmaTileShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，435](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L435)

<a id="source-4d2b5f109a260a"></a> 在本实现 `ClusterShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，436](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L436)

<a id="source-73b4ede4e31ca4"></a> 在本实现 `MmaTileShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，544](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L544)

<a id="source-00b9f12d294473"></a> 在本实现 `MmaTileShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，544](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L544)

<a id="source-f2e04b1ff2f385"></a> 在本实现 `MmaTileShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，544](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L544)

<a id="source-9728f0bb6393e8"></a> 在本实现 `ClusterShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，545](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L545)

<a id="source-11f57609f6f28a"></a> 在本实现 `ClusterShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，545](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L545)

<a id="source-e5e051e07434a7"></a> 在本实现 `ClusterShape_MNK`。绑定 cute::Shape（剩余模板参数见原行）。 [blackwell_functionality.md，545](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L545)

<a id="source-2a925427a82382"></a> 在本实现 `ThreadblockShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，396](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L396)

<a id="source-e5ba138dfc453c"></a> 在本实现 `ThreadblockShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，396](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L396)

<a id="source-7d7a8cb17eb04f"></a> 在本实现 `ClusterShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，401](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L401)

<a id="source-025240e4c20624"></a> 在本实现 `ClusterShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，401](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L401)

<a id="source-ae9d5c00179a86"></a> 在本实现 `InstructionShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，407](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L407)

<a id="source-dcba83fbadcb32"></a> 在本实现 `InstructionShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，407](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L407)

<a id="source-92e13ea904d772"></a> 在本实现 `WarpCount`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，423](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L423)

<a id="source-bda3b7a5a4e1fb"></a> 在本实现 `WarpCount`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，423](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L423)

<a id="source-b032d3c5108794"></a> 在本实现 `WarpShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，424](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L424)

<a id="source-c58731c7901060"></a> 在本实现 `WarpShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，424](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L424)

<a id="source-412dea58636bde"></a> 在本实现 `WarpMma`。绑定 cutlass::gemm::warp::DefaultMmaTensorOp（剩余模板参数见原行）。 [gemm_api.md，232](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api.md#L232)

<a id="source-679f451addda56"></a> 在本实现 `WarpMma`。绑定 cutlass::gemm::warp::DefaultMmaTensorOp（剩余模板参数见原行）。 [gemm_api.md，232](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api.md#L232)

<a id="source-c7058a1f5d7485"></a> 在本实现 `ClusterShape`。绑定 ClusterShape_（剩余模板参数见原行）。 [gemm_api_3x.md，283](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api_3x.md#L283)

<a id="source-f045cdf7d492e4"></a> 在本实现 `ClusterShape`。绑定 ClusterShape_（剩余模板参数见原行）。 [gemm_api_3x.md，283](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L283)

<a id="source-c0974550bc3b27"></a> 在本实现 `TilesShape`。绑定 Shape（剩余模板参数见原行）。 [quickstart.md，372](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L372)

<a id="source-0c36e6c47269d7"></a> 在本实现 `TilesShape`。绑定 Shape（剩余模板参数见原行）。 [quickstart.md，372](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L372)

<a id="source-f9375da9101b35"></a> 在本实现 `ClusterShape`。绑定 Shape（剩余模板参数见原行）。 [quickstart.md，373](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L373)

<a id="source-6ad214344dcee8"></a> 在本实现 `ClusterShape`。绑定 Shape（剩余模板参数见原行）。 [quickstart.md，373](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L373)

<a id="source-2fe94f4007430e"></a> 在本实现 `MmaTileShape`。绑定 cute::Shape（剩余模板参数见原行）。 [quickstart.md，678](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L678)

<a id="source-c70ec2aec70aae"></a> 在本实现 `MmaTileShape`。绑定 cute::Shape（剩余模板参数见原行）。 [quickstart.md，678](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L678)

<a id="source-b41c460e8cbcea"></a> 在本实现 `ClusterShape`。绑定 cute::Shape（剩余模板参数见原行）。 [quickstart.md，679](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L679)

<a id="source-ed5045a0844f10"></a> 在本实现 `ClusterShape`。绑定 cute::Shape（剩余模板参数见原行）。 [quickstart.md，679](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L679)

<a id="source-fd37072cc159ac"></a> 在本实现 `Shape_MNK`。绑定 Shape（剩余模板参数见原行）。 [0t_mma_atom.md，190](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L190)

<a id="source-d99ad66d3e4e32"></a> 在本实现 `Shape_MNK`。绑定 Shape（剩余模板参数见原行）。 [0t_mma_atom.md，234](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L234)

<a id="source-778653c593481f"></a> 在本实现 `ThreadblockShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，398](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L398)

<a id="source-721cbf0435e479"></a> 在本实现 `ClusterShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，403](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L403)

<a id="source-d5cd554ad8ac3f"></a> 在本实现 `InstructionShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，409](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L409)

<a id="source-d6827608705597"></a> 在本实现 `WarpCount`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，425](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L425)

<a id="source-56bbd5a0009de1"></a> 在本实现 `WarpShape`。绑定 cutlass::gemm::GemmShape（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，426](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L426)

<a id="source-e81408dff7c7d4"></a> 在本实现 `WarpMma`。绑定 cutlass::gemm::warp::DefaultMmaTensorOp（剩余模板参数见原行）。 [gemm_api.md，234](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api.md#L234)

<a id="source-ebc88ee395b54d"></a> 在本实现 `ClusterShape`。绑定 ClusterShape_（剩余模板参数见原行）。 [gemm_api_3x.md，285](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L285)

<a id="source-b24f0142d77c83"></a> 在本实现 `TilesShape`。绑定 Shape（剩余模板参数见原行）。 [quickstart.md，369](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L369)

<a id="source-f7c0f392af7511"></a> 在本实现 `ClusterShape`。绑定 Shape（剩余模板参数见原行）。 [quickstart.md，370](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L370)

<a id="source-5c06d45369e605"></a> 在本实现 `MmaTileShape`。绑定 cute::Shape（剩余模板参数见原行）。 [quickstart.md，675](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L675)

<a id="source-15d0f959fff32f"></a> 在本实现 `ClusterShape`。绑定 cute::Shape（剩余模板参数见原行）。 [quickstart.md，676](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L676)

<a id="source-9fd68aa567477d"></a> 入口 `bench_warp_reduce(state)` 转调 make_unrolled_kernel, cuda.device_array。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_warp_reduce.py，23](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/coop/bench_warp_reduce.py#L23)

<a id="source-86c4be81d5aae7"></a> `get_smem_size(self,tile_description)`：该函数显式返回 smem_size。 [frontend_base.py，257](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L257)

<a id="source-8e25322ff9b87d"></a> 入口 `sm90_epilogue_smem_size(self,tile_description)` 转调 self.sm90_epilogue_tile, self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，96](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L96)

<a id="source-9a0906beb518f8"></a> `get_smem_size(self,tile_description)`：该函数显式返回 smem_size。 [frontend_base.py，267](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L267)

<a id="source-b0bd8dd2a39445"></a> `get_smem_size(self,tile_description)`：该函数显式返回 smem_size。 [frontend_base.py，267](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L267)

<a id="source-f5a7069ec3da69"></a> 入口 `sm90_or_sm100_epilogue_smem_size(self,tile_description)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，101](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L101)

<a id="source-d3faab798bb506"></a> 入口 `sm90_or_sm100_epilogue_smem_size(self,tile_description)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，101](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L101)

<a id="source-ca0edfc83507fb"></a> 入口 `sm90_epilogue_smem_size(self,tile_description)` 转调 self.sm90_epilogue_tile, self.sm90_or_sm100_epilogue_smem_size。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，143](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L143)

<a id="source-5c7c9f57417a49"></a> 入口 `sm90_epilogue_smem_size(self,tile_description)` 转调 self.sm90_epilogue_tile, self.sm90_or_sm100_epilogue_smem_size。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，143](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L143)

<a id="source-847da7dc4dd40c"></a> 入口 `sm100_epilogue_smem_size(self,tile_description)` 转调 self.sm100_epilogue_tile, self.sm90_or_sm100_epilogue_smem_size。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，250](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L250)

<a id="source-9ef95d365bee47"></a> 入口 `sm100_epilogue_smem_size(self,tile_description)` 转调 self.sm100_epilogue_tile, self.sm90_or_sm100_epilogue_smem_size。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，250](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L250)

[返回接口的参数、形状和实际转调专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
