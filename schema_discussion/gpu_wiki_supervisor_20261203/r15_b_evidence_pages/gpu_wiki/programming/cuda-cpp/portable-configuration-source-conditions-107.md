# PORTABLE · 内核配置如何取值（107）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d2fd21feaaf50"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_prefetch_policy` 取 `['tmapf']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L370)

<a id="rule-2d985708f8c11"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_prefetch_policy` 取 `['tmapf']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L370)

<a id="rule-0646fd813d89c"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_tile_k` 取 `['x768_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L359)

<a id="rule-f9cb1837251b0"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_tile_k` 取 `['x768_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L359)

<a id="rule-79c6cde7f587e"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_tile_k` 取 `['x768_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L358)

<a id="rule-33ebeaf943e05"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_tile_k` 取 `['x768_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L358)

<a id="rule-b7128fb1885f4"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch`。缩放项 `sm103_block_scaled_tile_k` 取 `['x768_']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L358)

<a id="rule-c09d49361ac59"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。坐标布局 `blockscaled_sm120_mma_layouts` 取 `['tn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L406)

<a id="rule-a9c17ed0a4e01"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。坐标布局 `blockscaled_sm120_mma_layouts` 取 `['tn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L406)

<a id="rule-3fbe38012061c"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。坐标布局 `blockscaled_sm120_mma_layouts` 取 `['tn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L405)

<a id="rule-78827cd89c813"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。坐标布局 `blockscaled_sm120_mma_layouts` 取 `['tn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L405)

<a id="rule-d5c27b45ffe43"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。坐标布局 `blockscaled_sm120_mma_layouts` 取 `['tn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L405)

<a id="rule-400c07ad20cf9"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。缩放项 `blockscaled_sm120_mma_kernel_cta_tiles` 取 `[['128x128']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L401)

<a id="rule-7abac8ec8fcb8"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。缩放项 `blockscaled_sm120_mma_kernel_cta_tiles` 取 `[['128x128']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L401)

<a id="rule-1cac5edfd51df"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。缩放项 `blockscaled_sm120_mma_kernel_cta_tiles` 取 `[['128x128']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L400)

<a id="rule-d5d256b777f9d"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。缩放项 `blockscaled_sm120_mma_kernel_cta_tiles` 取 `[['128x128']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L400)

<a id="rule-3e0722393e2b7"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' and is_supported_arch；非（arch in ['100a', '100f']）；非（arch in ['101a', '101f', '110a', '110f']）；非（arch in ['103a']）；arch in ['120a', '120f', '121a', '121f']`。缩放项 `blockscaled_sm120_mma_kernel_cta_tiles` 取 `[['128x128']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L400)

<a id="rule-4b9c63ca6997d"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'`。几何形状 `problem_shapes_k` 取 `[min_k, max_k]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L694)

<a id="rule-daf0f24a6e822"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'`。几何形状 `problem_shapes_k` 取 `[min_k, max_k]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L631)

<a id="rule-dc6fbebbd03bf"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'`。几何形状 `problem_shapes_k` 取 `[min_k, max_k]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L694)

<a id="rule-4ffd46176ae64"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'`。几何形状 `problem_shapes_k` 取 `[min_k, max_k]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L639)

<a id="rule-d92c4d5ba3dc4"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'`。几何形状 `problem_shapes_k` 取 `[min_k, max_k]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L639)

<a id="rule-c5a99f675e291"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'`。几何形状 `problem_shapes_k` 取 `[min_k, max_k]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L640)

<a id="rule-3e8cfbbd36141"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'；'stream_k' in kernel_name`。几何形状 `problem_shapes_k` 取 `[max_k, cta_tile_shape_k * 32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L699)

<a id="rule-eb95c0bbfa965"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'；'stream_k' in kernel_name`。几何形状 `problem_shapes_k` 取 `[max_k, cta_tile_shape_k * 32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L635)

<a id="rule-c2d776507b61e"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'；'stream_k' in kernel_name`。几何形状 `problem_shapes_k` 取 `[max_k, cta_tile_shape_k * 32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L699)

<a id="rule-ed0fbc854583d"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'；'stream_k' in kernel_name`。几何形状 `problem_shapes_k` 取 `[max_k, cta_tile_shape_k * 32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L644)

<a id="rule-c487ad644b342"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'；'stream_k' in kernel_name`。几何形状 `problem_shapes_k` 取 `[max_k, cta_tile_shape_k * 32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L644)

<a id="rule-267803466bdc0"></a> `emit_gemm_kernel_testlist`。分支 `mode == 'functional_L0' or mode == 'functional_L1'；'stream_k' in kernel_name`。几何形状 `problem_shapes_k` 取 `[max_k, cta_tile_shape_k * 32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L645)

<a id="rule-1e32dc8727dcb"></a> `emit_gemm_kernel_testlist`。分支 `非（dynamic_cluster）`。cluster 配置 `runtime_cluster_shapes` 取 `[operation.tile_description.cluster_shape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L663)

<a id="rule-02466b3a16a89"></a> `emit_gemm_kernel_testlist`。分支 `非（dynamic_cluster）`。cluster 配置 `runtime_cluster_shapes` 取 `[operation.tile_description.cluster_shape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L600)

<a id="rule-6cbd29f0991e9"></a> `emit_gemm_kernel_testlist`。分支 `非（dynamic_cluster）`。cluster 配置 `runtime_cluster_shapes` 取 `[operation.tile_description.cluster_shape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L663)

<a id="rule-a206be510c63a"></a> `emit_gemm_kernel_testlist`。分支 `非（dynamic_cluster）`。cluster 配置 `runtime_cluster_shapes` 取 `[operation.tile_description.cluster_shape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L608)

<a id="rule-3d471586978d7"></a> `emit_gemm_kernel_testlist`。分支 `非（dynamic_cluster）`。cluster 配置 `runtime_cluster_shapes` 取 `[operation.tile_description.cluster_shape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L608)

<a id="rule-7e9a31d15730d"></a> `emit_gemm_kernel_testlist`。分支 `非（dynamic_cluster）`。cluster 配置 `runtime_cluster_shapes` 取 `[operation.tile_description.cluster_shape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L609)

<a id="rule-94881e584087f"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_0` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[0], sm120_mma_kernel_cta_tiles[0]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L516)

<a id="rule-1da3524ab42e6"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_0` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[0], sm120_mma_kernel_cta_tiles[0]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L516)

<a id="rule-ae504e9a23012"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_0` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[0], sm120_mma_kernel_cta_tiles[0]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L479)

<a id="rule-912f1042d6d11"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_0` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[0], sm120_mma_kernel_cta_tiles[0]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L479)

<a id="rule-5ac4d1fbdfa0a"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_0` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[0], sm120_mma_kernel_cta_tiles[0]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L479)

<a id="rule-99aed650d2933"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_1` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[1], sm120_mma_kernel_cta_tiles[1]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L517)

<a id="rule-d7fbb9cdfcc77"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_1` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[1], sm120_mma_kernel_cta_tiles[1]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L517)

<a id="rule-0b5b20a42225d"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_1` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[1], sm120_mma_kernel_cta_tiles[1]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L480)

<a id="rule-1ae81e8957fca"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_1` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[1], sm120_mma_kernel_cta_tiles[1]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L480)

<a id="rule-21c130e68ba8e"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_1` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[1], sm120_mma_kernel_cta_tiles[1]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L480)

<a id="rule-69ffd35293222"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_2` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[2], sm120_mma_kernel_cta_tiles[2]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L518)

<a id="rule-b3b87b35956d3"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_2` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[2], sm120_mma_kernel_cta_tiles[2]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L518)

<a id="rule-a0a9b40e2977a"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_2` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[2], sm120_mma_kernel_cta_tiles[2]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L481)

<a id="rule-10362e5f1fe55"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_2` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[2], sm120_mma_kernel_cta_tiles[2]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L481)

<a id="rule-5ecb5901ac721"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_2` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[2], sm120_mma_kernel_cta_tiles[2]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L481)

<a id="rule-14b37ae7584ac"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_3` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[3], sm120_mma_kernel_cta_tiles[3]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L519)

<a id="rule-b4ae0bb7a29fe"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_3` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[3], sm120_mma_kernel_cta_tiles[3]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L519)

<a id="rule-631f119c18eeb"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_3` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[3], sm120_mma_kernel_cta_tiles[3]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L482)

<a id="rule-2a4b8486dd60e"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_3` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[3], sm120_mma_kernel_cta_tiles[3]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L482)

<a id="rule-3daaf54b19a40"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_sm120_mma_3` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm120_mma_instruction_shapes[3], sm120_mma_kernel_cta_tiles[3]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L482)

<a id="rule-eb96738417e72"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_supermma_0` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [supermma_instruction_shapes[0], supermma_kernel_cta_tiles[0]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L476)

<a id="rule-93e2e4f8c067f"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_supermma_1` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [supermma_instruction_shapes[1], supermma_kernel_cta_tiles[1]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L477)

<a id="rule-4b3c3067dd90f"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_supermma_2` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [supermma_instruction_shapes[2], supermma_kernel_cta_tiles[2]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L478)

<a id="rule-6816cbd972bc0"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `filter_regex_supermma_3` 取 `'cutlass_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [supermma_instruction_shapes[3], supermma_kernel_cta_tiles[3]]]) + ').*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L479)

<a id="rule-22640413f7c2f"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `sm100_mma_filter_regex_1sm` 取 `'cutlass3x_sm100_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm100_mma_cluster_size, sm100_mma_layouts]]) + ').*1sm.*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L421)

<a id="rule-5e559297d9872"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `sm100_mma_filter_regex_1sm` 取 `'cutlass3x_sm100_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm100_mma_cluster_size, sm100_mma_layouts]]) + ').*1sm.*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L421)

<a id="rule-0794bfe01c149"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `sm100_mma_filter_regex_1sm` 取 `'cutlass3x_sm100_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm100_mma_cluster_size, sm100_mma_layouts]]) + ').*1sm.*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L421)

<a id="rule-25750a22c664d"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `sm100_mma_filter_regex_2sm` 取 `'cutlass3x_sm100_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm100_mma_cluster_size, sm100_mma_layouts]]) + ').*2sm.*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L422)

<a id="rule-fd97294e16b8d"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `sm100_mma_filter_regex_2sm` 取 `'cutlass3x_sm100_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm100_mma_cluster_size, sm100_mma_layouts]]) + ').*2sm.*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L422)

<a id="rule-196fa03d3389e"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。MMA 组织 `sm100_mma_filter_regex_2sm` 取 `'cutlass3x_sm100_tensorop.*(' + ').*('.join(['&#124;'.join(x) for x in [sm100_mma_cluster_size, sm100_mma_layouts]]) + ').*2sm.*'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L422)

<a id="rule-3b64a175f30da"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `block_scaled_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L473)

<a id="rule-b1aeccf014549"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `block_scaled_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L473)

<a id="rule-86a297e885ff2"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `block_scaled_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L436)

<a id="rule-55055819254b3"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `block_scaled_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L436)

<a id="rule-464f2aae406b1"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `block_scaled_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L436)

<a id="rule-197442a652481"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `block_scaled_cluster_size` 取 `['4x4x1', '2x1x1', '0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L434)

<a id="rule-3b68a2c4aaf5f"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `sm100_mma_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L453)

<a id="rule-5cf8c7c653bc3"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `sm100_mma_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L413)

<a id="rule-5ac8b526591e5"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `sm100_mma_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L453)

<a id="rule-453369a2b08c8"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `sm100_mma_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L416)

<a id="rule-634b5f545ad7b"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `sm100_mma_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L416)

<a id="rule-bf39951e7de66"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。cluster 配置 `sm100_mma_cluster_size` 取 `['0x0x1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L416)

<a id="rule-cee394064bafc"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。tile 配置 `sm120_mma_kernel_cta_tiles` 取 `[['256x128'], ['128x128'], ['128x64'], ['64x64']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L490)

<a id="rule-e6a84128dfc63"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。tile 配置 `sm120_mma_kernel_cta_tiles` 取 `[['256x128'], ['128x128'], ['128x64'], ['64x64']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L490)

<a id="rule-f4c87c6c92e97"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。tile 配置 `sm120_mma_kernel_cta_tiles` 取 `[['256x128'], ['128x128'], ['128x64'], ['64x64']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L453)

<a id="rule-9731a91d19851"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。tile 配置 `sm120_mma_kernel_cta_tiles` 取 `[['256x128'], ['128x128'], ['128x64'], ['64x64']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L453)

<a id="rule-741e633d0d86f"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。tile 配置 `sm120_mma_kernel_cta_tiles` 取 `[['256x128'], ['128x128'], ['128x64'], ['64x64']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L453)

<a id="rule-93fe2026ddf92"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。tile 配置 `supermma_kernel_cta_tiles` 取 `[['256x128'], ['128x128'], ['128x64'], ['64x64']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L450)

<a id="rule-dbe6265e7cb0a"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。几何形状 `block_scaled_instruction_shape` 取 `[['128x128', '128x192', '128x256'], ['256x128', '256x192', '256x256']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L436)

<a id="rule-e44e732a498ae"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。几何形状 `sm100_mma_instruction_shape` 取 `[['64x128', '128x128', '128x256'], ['128x128', '256x128', '256x256']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L418)

<a id="rule-7ba2375260bd4"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L474)

<a id="rule-60673617d0fb2"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L435)

<a id="rule-745d83b4fa613"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L474)

<a id="rule-15cf0292978f2"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L437)

<a id="rule-2a4519fc3b024"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L437)

<a id="rule-30f656b9878b9"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `block_scaled_layouts` 取 `['tnt']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L437)

<a id="rule-13bf04c703678"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L457)

<a id="rule-47bfc1c62221d"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/emit_kernel_listing.py#L417)

<a id="rule-ef2b95d470f2b"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L457)

<a id="rule-ed17ab9c48905"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L420)

<a id="rule-e790ba464aea2"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/emit_kernel_listing.py#L420)

<a id="rule-6b02a38981981"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。坐标布局 `sm100_mma_layouts` 取 `['tnt', 'ntn']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/emit_kernel_listing.py#L420)

<a id="rule-b862c5f178959"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。缩放项 `sm103_block_scaled_data_type` 取 `['ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2', 'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/emit_kernel_listing.py#L468)

<a id="rule-b9532e7f79b66"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。缩放项 `sm103_block_scaled_data_type` 取 `['ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2', 'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/emit_kernel_listing.py#L468)

<a id="rule-ed38a1f0c8d48"></a> `emit_gemm_kernel_testlist`。分支 `非（mode == 'functional_L0' and is_supported_arch）；mode == 'functional_L1'`。缩放项 `sm103_block_scaled_data_type` 取 `['ue8m0xe2m1_ue8m0xe2m1_f32_f16_e5m2', 'ue8m0xe2m1_ue8m0xe2m1_f32_f16_ue8m0xe2m1']`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/emit_kernel_listing.py#L431)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
