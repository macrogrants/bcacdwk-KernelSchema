# PORTABLE · 输入与测试条件（19）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-326fe89eb349b"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`mask_block_cnt.ndim` 不等于 `3`） 或 （`mask_block_idx.ndim` 不等于 `4`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L172)

<a id="rule-2bbba566d18d0"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`mask_block_cnt` 对象是 `None`） 或 （`mask_block_idx` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L353)

<a id="rule-88f087e34b188"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`mask_block_cnt` 对象是 `None`） 或 （`mask_block_idx` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L170)

<a id="rule-ec98622ed1a37"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`sparse_block_size_q` 对象是 `None`） 且 （（`max_block_size` 不等于 `min_block_size`） 且 （`base_m_block` 不等于 `1`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L149)

<a id="rule-68b069d014d48"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`sparse_block_size_q` 对象是 `None`） 且 （（`sparse_block_size_q` 对象是 `None`） 且 （`base_m_block` 不等于 `1`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L331)

<a id="rule-3aa7b7f27081e"></a> `inner_product`。分支 `is_tuple(a)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L74)

<a id="rule-f84cb784fa9d9"></a> `inner_product`。分支 `is_tuple(a)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L74)

<a id="rule-4f0a5ea3ba4cf"></a> `inner_product`。分支 `is_tuple(a)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L74)

<a id="rule-9cf65e3d268b2"></a> `inner_product`。分支 `非（is_tuple(a)）`。断言要求 以下条件不成立（`is_tuple(b)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L77)

<a id="rule-5c31873fce395"></a> `inner_product`。分支 `非（is_tuple(a)）`。断言要求 以下条件不成立（`is_tuple(b)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L77)

<a id="rule-dda45d8141b31"></a> `inner_product`。分支 `非（is_tuple(a)）`。断言要求 以下条件不成立（`is_tuple(b)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L77)

<a id="rule-4af687e6c23ab"></a> `interleave_linear_and_gate`。断言要求 `sizes[dim] % (group_size * 2)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L73)

<a id="rule-c5554f8719bc2"></a> `is_sm100_family`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L48)

<a id="rule-d09163ead7a0e"></a> `is_sm100_family`。返回 `False` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L47)

<a id="rule-e1f90f0184f62"></a> `layernorm_fwd`。断言要求 `weight.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1526)

<a id="rule-24519814a7878"></a> `layernorm_fwd`。断言要求 `weight.dtype` 等于 `torch.float32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1528)

<a id="rule-f8ab2a6e2b0a4"></a> `layernorm_fwd`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1525)

<a id="rule-2bf30afed4d13"></a> `layernorm_fwd`。断言要求 `x.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1527)

<a id="rule-858e77486541e"></a> `layernorm_fwd`。分支 `bias is not None`。断言要求 `bias.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1530)

<a id="rule-98ded690b163c"></a> `layernorm_fwd`。分支 `bias is not None`。断言要求 `bias.dtype` 等于 `torch.float32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1531)

<a id="rule-348f04c2ba049"></a> `m64_half_partition_offset`。断言要求 `partition` 属于 `('lower', 'upper')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L39)

<a id="rule-78f3d3c140a71"></a> `main`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L255)

<a id="rule-00feda3518efd"></a> `main`。抛出 `RuntimeError` 的分支条件为 `major` 不等于 `10`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L257)

<a id="rule-820df54bbc669"></a> `main`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L254)

<a id="rule-4105ac31655ec"></a> `main`。抛出 `ValueError` 的分支条件为 `args.dim % headdim` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L279)

<a id="rule-98327f8b74d0d"></a> `main`。抛出 `既有异常` 的分支条件为 `(args.check and args.check_quantization_only) and (非（'out of memory' in str(e).lower()）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L364)

<a id="rule-96ea6315e1af1"></a> `main`。抛出 `既有异常` 的分支条件为 `(非（'out of memory' in str(e).lower()）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L305)

<a id="rule-7652150dc4ac4"></a> `make_cotiled_copy`。断言要求 `cute.is_static(atom_layout_tv.type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L872)

<a id="rule-4c375628619ba"></a> `make_cotiled_copy`。断言要求 `cute.is_static(data_layout.type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L873)

<a id="rule-ca64bf0589bf8"></a> `make_cotiled_copy`。断言要求 `data_layout_v_to_check` 等于 `atom_layout_v_to_check`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L898)

<a id="rule-6f1a159a87237"></a> `make_packgqa_tiled_tma_atom`。断言要求 `cta_tiler[0] % qhead_per_kvhead` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L60)

<a id="rule-c117a0b27e215"></a> `make_packgqa_tiled_tma_atom`。断言要求 `cta_tiler[0] % qhead_per_kvhead` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L60)

<a id="rule-345b7c03d4fcd"></a> `make_packgqa_tiled_tma_atom`。断言要求 `cta_tiler[0] % qhead_per_kvhead` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L63)

<a id="rule-4ae698d3f6e93"></a> `make_pipeline_state`。分支 `非（type is PipelineUserType.Producer）；非（type is PipelineUserType.Consumer）`。断言要求 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pipeline.py#L95)

<a id="rule-10b88d21293ec"></a> `make_pipeline_state`。分支 `非（type is PipelineUserType.Producer）；非（type is PipelineUserType.Consumer）`。断言要求 `False`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L83)

<a id="rule-d622aa2ca19b9"></a> `make_pipeline_state`。分支 `非（type is PipelineUserType.Producer）；非（type is PipelineUserType.Consumer）`。断言要求 `False`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pipeline.py#L98)

<a id="rule-49d6d7406b247"></a> `make_ptr`。抛出 `TypeError` 的分支条件为 `(非（isinstance(value, int)）) and (非（isinstance(value, ctypes._Pointer)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L347)

<a id="rule-70857f838c75a"></a> `make_ptr`。分支 `非（isinstance(value, int)）；isinstance(value, ctypes._Pointer)`。断言要求 `address_value` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L345)

<a id="rule-a6e50faf830ad"></a> `make_smem_layout_kmajor`。断言要求 `cols % k_inst` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L31)

<a id="rule-f361279eb9a07"></a> `make_smem_layout_mnmajor`。断言要求 `atom_rows % mn_contiguous` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L75)

<a id="rule-3e3cb6942bf6b"></a> `make_smem_layout_mnmajor`。断言要求 `cols % k_inst` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L68)

<a id="rule-9f64b59e6829e"></a> `make_tiled_mma_for_arch`。抛出 `NotImplementedError` 的分支条件为 `(非（arch.major == 9）) and (arch.major in [8, 12]) and (非（spec.A.dtype.width == 16）)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L114)

<a id="rule-0c0d6c4af8f0e"></a> `make_tiled_mma_for_arch`。分支 `arch.major == 9`。断言要求 `cta_group` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L82)

<a id="rule-35643c596af4c"></a> `make_tiled_mma_for_arch`。分支 `arch.major == 9`。断言要求 `permutation_mnk` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L84)

<a id="rule-574bda6a83788"></a> `make_tiled_mma_for_arch`。分支 `arch.major == 9`。断言要求 `source` 属于 `('SS', 'RS')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L83)

<a id="rule-b6e815d6982bf"></a> `make_tiled_mma_for_arch`。分支 `非（arch.major == 9）；arch.major in [8, 12]`。断言要求 `cta_group` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L108)

<a id="rule-eda21be29d5ff"></a> `make_tiled_mma_for_arch`。分支 `非（arch.major == 9）；arch.major in [8, 12]`。断言要求 `source` 属于 `('SS', 'RS')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L109)

<a id="rule-de962e7cc14e1"></a> `make_tiled_mma_for_arch`。分支 `非（arch.major == 9）；非（arch.major in [8, 12]）；arch.major in [10, 11]`。断言要求 `permutation_mnk` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L132)

<a id="rule-ef8cc12b3fd0a"></a> `make_tiled_mma_for_arch`。分支 `非（arch.major == 9）；非（arch.major in [8, 12]）；arch.major in [10, 11]`。断言要求 `source` 属于 `('SS', 'TS')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L131)

<a id="rule-155be8da31cfa"></a> `make_tmem_copy`。断言要求 `num_bits` 等于 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L57)

<a id="rule-d8f0656687cc4"></a> `make_tmem_copy`。断言要求 `num_dp` 等于 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L56)

<a id="rule-3ef546595598e"></a> `make_tmem_layout`。断言要求 `len(shape)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L67)

<a id="rule-2a2cd196c971f"></a> `make_tmem_layout`。断言要求 `rows` 属于 `(64, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L70)

<a id="rule-c061578ad63c0"></a> `make_tmem_layout`。断言要求 `stage` 属于 `(1, 2, 3, 4)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L68)

<a id="rule-d8dfc413dc57d"></a> `make_tmem_layout`。分支 `rows == 64；interleaved`。断言要求 `stage` 不等于 `3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L76)

<a id="rule-73066e96f4ed2"></a> `mma_partition_A_vec`。断言要求 `cute.rank(sVec)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L300)

<a id="rule-08ffdd37547b7"></a> `mma_partition_A_vec`。断言要求 `sVec.stride[0]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L301)

<a id="rule-2633eee7b41ca"></a> `mma_partition_C_vec`。断言要求 `cute.rank(sVec)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L283)

<a id="rule-9d4eafa3ef9ad"></a> `mma_partition_C_vec`。断言要求 `sVec.stride[0]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L284)

<a id="rule-25c0805a2e3b6"></a> `moe_sort`。断言要求 `token_final_scales.dim()` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L571)

<a id="rule-cc4385b12188c"></a> `moe_sort`。断言要求 `token_final_scales.size(0)` 等于 `num_tokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L577)

<a id="rule-3a3c7a747f642"></a> `moe_sort`。断言要求 `token_final_scales.size(1)` 等于 `top_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L580)

<a id="rule-6f73148875f1b"></a> `moe_sort`。断言要求 `token_selected_experts.dim()` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L570)

<a id="rule-9797d5882f30d"></a> `moe_sort`。断言要求 `token_selected_experts.size(1)` 等于 `top_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L574)

<a id="rule-6626a02fbc238"></a> `multi_process_parallel`。断言要求 `procs[i].exitcode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L477)

<a id="rule-a69f0b80cfcff"></a> `normalize_block_sparse_config`。抛出 `ValueError` 的分支条件为 `sparse_block_size_kv` 不等于 `n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L542)

<a id="rule-8323c30d98cb0"></a> `normalize_block_sparse_config`。抛出 `ValueError` 的分支条件为 `sparse_block_size_kv` 不等于 `n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L321)

<a id="rule-0e36441325686"></a> `normalize_block_sparse_config`。抛出 `ValueError` 的分支条件为 （`tensors.cu_total_m_blocks` 对象不同于 `None`） 且 （（`sparse_block_size_q` 对象不同于 `None`） 且 （`sparse_block_size_q` 不等于 `base_m_block`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L548)

<a id="rule-84269bed3b83d"></a> `normalize_block_sparse_config_bwd`。抛出 `ValueError` 的分支条件为 `sparse_block_size_kv` 不等于 `n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L606)

<a id="rule-076a253549fb0"></a> `normalize_block_sparse_config_bwd`。抛出 `ValueError` 的分支条件为 `sparse_block_size_kv` 不等于 `n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L372)

<a id="rule-e2316c3a34243"></a> `normalize_block_sparse_config_bwd`。抛出 `ValueError` 的分支条件为 `sparse_block_size_q` 不等于 `q_subtile_factor * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L601)

<a id="rule-da512bfa249af"></a> `normalize_block_sparse_config_bwd`。抛出 `ValueError` 的分支条件为 `sparse_block_size_q` 不等于 `subtile_factor * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L367)

<a id="rule-d62f257b19489"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`full_cnt` 对象不同于 `None`） 且 （`mask_cnt.device` 不等于 `full_cnt.device`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L443)

<a id="rule-1ab1ea7e612ad"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`full_cnt` 对象不同于 `None`） 且 （`mask_cnt.device` 不等于 `full_cnt.device`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L258)

<a id="rule-3659f80fdb5de"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`mask_cnt` 对象是 `None`） 或 （`mask_idx` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L431)

<a id="rule-112019c021b32"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`mask_cnt` 对象是 `None`） 或 （`mask_idx` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L246)

<a id="rule-250eaaaac6643"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`spt` 对象不同于 `None`） 且 （`dq_write_order` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L465)

<a id="rule-f3559d9b1e03c"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`spt` 对象不同于 `None`） 且 （以下条件不成立（`isinstance(spt, bool)`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L463)

<a id="rule-eda03f12150d4"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`tensors.mask_block_cnt` 对象是 `None`） 或 （`tensors.mask_block_idx` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L419)

<a id="rule-6f7bb9351d655"></a> `normalize_block_sparse_tensors`。抛出 `ValueError` 的分支条件为 （`tensors.mask_block_cnt` 对象是 `None`） 或 （`tensors.mask_block_idx` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L234)

<a id="rule-ec02777834dcf"></a> `offset_ragged_tensor`。分支 `ptr_shift`。断言要求 `rank` 至少为 `ragged_dim + 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L393)

<a id="rule-3d25043bdedcb"></a> `offset_ragged_tensor`。分支 `非（ptr_shift）`。断言要求 `rank` 至少为 `ragged_dim + 3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L398)

<a id="rule-cd69dc0c02022"></a> `online_softmax_reduce`。断言要求 `x.dtype` 等于 `Float32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L198)

<a id="rule-d39524e931c87"></a> `online_softmax_reduce`。分支 `const_expr(reduction_buffer is not None)`。断言要求 （`cluster_n` 等于 `1`） 或 （`mbar_ptr` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L217)

<a id="rule-1c52482c0dfc0"></a> `online_softmax_reduce`。分支 `const_expr(reduction_buffer is not None)；const_expr(warps_per_row > 1 or cluster_n > 1)`。断言要求 `reduction_buffer.element_type` 等于 `Int64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L221)

<a id="rule-8bd1a33d65d86"></a> `operand_leading_atom`。断言要求 `cta_group` 属于 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L46)

<a id="rule-a6461b36a1c68"></a> `operand_leading_atom`。断言要求 `full_rows % inst_rows` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L49)

<a id="rule-177182e9b2334"></a> `operand_leading_atom`。断言要求 `inst_rows % cta_group` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L52)

<a id="rule-a783e325ac236"></a> `optimal_sort`。断言要求 `n` 属于 `networks`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/sorting_networks.py#L117)

<a id="rule-6fd09555922a4"></a> `pack_scale_2d_to_blocked_contig`。断言要求 `scale_2d.dim()` 等于 `3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L246)

<a id="rule-b5d76c09169c9"></a> `patch`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`os.path.isfile(CUTE_DSL_PTXAS_PATH)`）） 或 （以下条件不成立（`os.access(CUTE_DSL_PTXAS_PATH, os.X_OK)`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_ptxas.py#L138)

<a id="rule-6563a68fe0f13"></a> `patch`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`os.path.isfile(CUTE_DSL_PTXAS_PATH)`）） 或 （以下条件不成立（`os.access(CUTE_DSL_PTXAS_PATH, os.X_OK)`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cute_dsl_ptxas.py#L140)

<a id="rule-14a7c9b86b4b1"></a> `patch`。断言要求 `CUTE_DSL_PTXAS_PATH` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_ptxas.py#L136)

<a id="rule-bd65a40ca1950"></a> `patch`。断言要求 `CUTE_DSL_PTXAS_PATH` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_dsl_ptxas.py#L253)

<a id="rule-c208da64b9e24"></a> `patch`。断言要求 `CUTE_DSL_PTXAS_PATH` 对象不同于 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cute_dsl_ptxas.py#L137)

<a id="rule-8334b61a8ac7f"></a> `patch`。断言要求 `os.environ.get('CUTE_DSL_KEEP_PTX', '0')` 等于 `'1'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_ptxas.py#L143)

<a id="rule-f3f0f86349319"></a> `patch`。断言要求 `os.environ.get('CUTE_DSL_KEEP_PTX', '0')` 等于 `'1'`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cute_dsl_ptxas.py#L142)

<a id="rule-a17cbf7426212"></a> `permute_Cregs_b32_for_ldsm`。断言要求 `cute.size(t.shape) % 4` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L128)

<a id="rule-b2c4a4e4a9665"></a> `permute_Cregs_b32_for_ldsm`。断言要求 `t.element_type.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L127)

<a id="rule-d87712d6eda89"></a> `permute_Cregs_b32_for_stsm`。断言要求 `cute.size(t.shape) % 4` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L85)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
