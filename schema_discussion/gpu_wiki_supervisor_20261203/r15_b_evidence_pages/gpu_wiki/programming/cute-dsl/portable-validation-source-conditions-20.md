# PORTABLE · 输入与测试条件（20）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c5541a84b923f"></a> `permute_Cregs_b32_for_stsm`。断言要求 `t.element_type.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L84)

<a id="rule-6d2bf18a1032b"></a> `permute_gated_Cregs_b16`。断言要求 `cute.size(t.shape) % 4` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L43)

<a id="rule-53b2ada43b5a2"></a> `permute_gated_Cregs_b16`。断言要求 `t.element_type.width` 等于 `16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L42)

<a id="rule-3c517056955f2"></a> `prefix_product`。分支 `is_tuple(a)；is_tuple(init)`。断言要求 `len(a)` 等于 `len(init)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L131)

<a id="rule-917e66b7beae6"></a> `prefix_product`。分支 `is_tuple(a)；is_tuple(init)`。断言要求 `len(a)` 等于 `len(init)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L126)

<a id="rule-6e43da8a4ad46"></a> `prefix_product`。分支 `is_tuple(a)；is_tuple(init)`。断言要求 `len(a)` 等于 `len(init)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L126)

<a id="rule-3f1a89b1d74e7"></a> `prefix_product`。分支 `非（is_tuple(a)）；is_tuple(init)`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L142)

<a id="rule-c254f84e0b72d"></a> `prefix_product`。分支 `非（is_tuple(a)）；is_tuple(init)`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L137)

<a id="rule-4a3029d0190fd"></a> `prefix_product`。分支 `非（is_tuple(a)）；is_tuple(init)`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L137)

<a id="rule-6452c446b72c7"></a> `rescale_O_with_external_scale`。断言要求 `cute.size(row_scale)` 等于 `cute.size(acc_O_mn, mode=[0])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L248)

<a id="rule-56f5b89ff82c4"></a> `resolve_mma_inst_k`。分支 `mma_inst_k is not None`。断言要求 `mma_inst_k` 大于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L60)

<a id="rule-ad031fe6dccbf"></a> `retry_on_oom.wrapper`。抛出 `既有异常` 的分支条件为 `(非（'out of memory' in str(e).lower()）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L52)

<a id="rule-7829ebee4d7fd"></a> `rms_final_reduce`。断言要求 `x.ndim` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L162)

<a id="rule-9f1e49f873229"></a> `rmsnorm_bwd_tuned`。抛出 `RuntimeError` 的分支条件为 `config` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1329)

<a id="rule-35b730993058b"></a> `rmsnorm_bwd_tuned`。抛出 `ValueError` 的分支条件为 `(非（dw_partial is not None）) and (非（db_partial is not None）) and (sm_count is None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1343)

<a id="rule-902102d9e239c"></a> `rmsnorm_fp4quant`。断言要求 `block_size` 属于 `[16, 32]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L877)

<a id="rule-e142c9188b761"></a> `rmsnorm_fp4quant`。断言要求 `hidden_size % block_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L875)

<a id="rule-70e5c1ec2938c"></a> `rmsnorm_fp4quant`。断言要求 `hidden_size` 至少为 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L876)

<a id="rule-734f7bfb4405f"></a> `rmsnorm_fwd_tuned`。抛出 `RuntimeError` 的分支条件为 `config` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L518)

<a id="rule-052475da9fd4c"></a> `row_reduce`。分支 `const_expr(reduction_buffer is not None)`。断言要求 （`cluster_n` 等于 `1`） 或 （`mbar_ptr` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L172)

<a id="rule-63a089ae7b04f"></a> `run`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L261)

<a id="rule-4c4d0beaed2af"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2002)

<a id="rule-587e03ab918b7"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1896)

<a id="rule-7c9ea1259c7b8"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L242)

<a id="rule-a8920dc1b0184"></a> `run`。抛出 `TypeError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L237)

<a id="rule-692eeec4d83ca"></a> `run`。抛出 `ValueError` 的分支条件为 `batches` 不等于 `len(seqlens)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1903)

<a id="rule-f4d3ae2b22534"></a> `run`。抛出 `ValueError` 的分支条件为 以下条件不成立（`can_implement`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L275)

<a id="rule-ec10939865e17"></a> `run`。断言要求 `len(k_ref_splits)` 等于 `max_pages_per_batch`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2170)

<a id="rule-9abf91afe3c6b"></a> `run`。断言要求 `logical_page_count` 不超过 `virtual_page_count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2157)

<a id="rule-5a3f1d3f7a634"></a> `run.create_barrier_flags`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L291)

<a id="rule-361d15c249c8d"></a> `s2t_get_copy_fn`。断言要求 `src_tensor.element_type` 等于 `dst_tensor.element_type`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1039)

<a id="rule-e98a45632a600"></a> `scale_blocked_for_cublas`。断言要求 （`scale_contig.is_contiguous()`） 且 （`scale_contig.dim()` 等于 `4`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L288)

<a id="rule-39cdf8f5afcc6"></a> `scale_view_for_kernel`。断言要求 `scale_contig.shape` 等于 `(l, rm, rk, 512)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L274)

<a id="rule-306f37f779a34"></a> `scale_view_for_kernel`。断言要求 `scale_contig.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L277)

<a id="rule-dc49697d7cd8a"></a> `shape_div`。分支 `is_tuple(a)；is_tuple(b)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L106)

<a id="rule-5a21150214865"></a> `shape_div`。分支 `is_tuple(a)；is_tuple(b)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L106)

<a id="rule-a5c0787cfbeb4"></a> `shape_div`。分支 `is_tuple(a)；is_tuple(b)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L106)

<a id="rule-0dab0892bd485"></a> `shape_div`。分支 `非（is_tuple(a)）；非（is_tuple(b)）`。断言要求 （`a % b` 等于 `0`） 或 （`b % a` 等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L119)

<a id="rule-e5b1ef4087a7b"></a> `shape_div`。分支 `非（is_tuple(a)）；非（is_tuple(b)）`。断言要求 （`a % b` 等于 `0`） 或 （`b % a` 等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L119)

<a id="rule-33e8f66d844e0"></a> `shape_div`。分支 `非（is_tuple(a)）；非（is_tuple(b)）`。断言要求 （`a % b` 等于 `0`） 或 （`b % a` 等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L119)

<a id="rule-a394a5cfc2d46"></a> `shuffle_sync`。断言要求 `value.width % 32` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L453)

<a id="rule-bff841e0ae832"></a> `shuffle_sync`。断言要求 `value.width % 32` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L534)

<a id="rule-737496f57fdbe"></a> `shuffle_sync`。断言要求 `value.width % 32` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L410)

<a id="rule-90a888d832ec1"></a> `slice_`。分支 `is_tuple(crd)；is_tuple(trg)`。断言要求 `len(crd)` 等于 `len(trg)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L213)

<a id="rule-3263955edc5a9"></a> `slice_`。分支 `is_tuple(crd)；is_tuple(trg)`。断言要求 `len(crd)` 等于 `len(trg)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L208)

<a id="rule-c239158177d11"></a> `slice_`。分支 `is_tuple(crd)；is_tuple(trg)`。断言要求 `len(crd)` 等于 `len(trg)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L208)

<a id="rule-fc4186597b9c4"></a> `slice_`。分支 `is_tuple(crd)；非（is_tuple(trg)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L217)

<a id="rule-ef3148530465f"></a> `slice_`。分支 `is_tuple(crd)；非（is_tuple(trg)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L212)

<a id="rule-ab38c2f1c2b09"></a> `slice_`。分支 `is_tuple(crd)；非（is_tuple(trg)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L212)

<a id="rule-7cb05072faae0"></a> `sm120_make_smem_layout_sfa`。断言要求 `blk_sf % mma_nsf` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L545)

<a id="rule-40db61ded54a0"></a> `sm120_make_smem_layout_sfa`。断言要求 `tile_shape_mnk[0] % (blk_mn // 2)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L528)

<a id="rule-d3d434afa8a24"></a> `sm120_make_smem_layout_sfa`。断言要求 `tile_shape_mnk[2] % (blk_sf * mma_nsf)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L539)

<a id="rule-48d8bcdbf8ac6"></a> `sm120_make_smem_layout_sfa`。断言要求 `tile_shape_mnk[2] % (sf_vec_size * blk_sf)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L542)

<a id="rule-13d6e22a837c3"></a> `sm120_make_smem_layout_sfa`。断言要求 （`sf_vec_size` 等于 `16`） 或 （`sf_vec_size` 等于 `32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L516)

<a id="rule-70c7b902f18e4"></a> `sm120_make_smem_layout_sfb`。断言要求 `blk_sf % mma_nsf` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L631)

<a id="rule-83e9e108ac599"></a> `sm120_make_smem_layout_sfb`。断言要求 `tile_shape_mnk[1] % (blk_mn // 8)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L603)

<a id="rule-87859215c6bef"></a> `sm120_make_smem_layout_sfb`。断言要求 `tile_shape_mnk[2] % (blk_sf * mma_nsf)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L625)

<a id="rule-7096991a8892a"></a> `sm120_make_smem_layout_sfb`。断言要求 `tile_shape_mnk[2] % (sf_vec_size * blk_sf)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L628)

<a id="rule-f29be66d7892d"></a> `sm120_make_smem_layout_sfb`。断言要求 `tile_shape_mnk[2] % sf_vec_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L607)

<a id="rule-78199f05fea5c"></a> `sm120_make_smem_layout_sfb`。断言要求 （`sf_vec_size` 等于 `16`） 或 （`sf_vec_size` 等于 `32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L601)

<a id="rule-cd275cd062eaa"></a> `sm90_get_smem_load_op`。抛出 `TypeError` 的分支条件为 以下条件不成立（`isinstance(elem_ty_c, cutlass.cutlass_dsl.NumericMeta)`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L469)

<a id="rule-79e46d0d84b48"></a> `sr_cvt_copy`。断言要求 （`isinstance(src.iterator, cute.Pointer)`） 且 （`src.memspace` 等于 `cute.AddressSpace.rmem`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L150)

<a id="rule-1d6e4acd8dad0"></a> `store_shared_remote`。断言要求 `isinstance(val, (Float32, Int32, cutlass.Int64))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L50)

<a id="rule-7512b052c874e"></a> `store_shared_remote_x4`。断言要求 `isinstance(val0, (Float32, Int32))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L76)

<a id="rule-c4c8c727c6dcf"></a> `sum_swap_shuffle`。断言要求 `numvec` 不超过 `32 // subwarp_size`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L316)

<a id="rule-8981985312948"></a> `sum_swap_shuffle`。断言要求 （`subwarp_size` 至少为 `1`） 且 （`subwarp_size` 不超过 `32`） 且 （`subwarp_size` 等于 `1 << int(math.log2(subwarp_size))`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L303)

<a id="rule-6164628d5ae47"></a> `sum_swap_shuffle`。断言要求 （`warp_size` 不超过 `32`） 且 （`warp_size % subwarp_size` 等于 `0`） 且 （`warp_size` 等于 `1 << int(math.log2(warp_size))`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L308)

<a id="rule-3b461055f378e"></a> `test_batch_decode_wrapper_cute_dsl_backend`。测试把 `'batch_size'` 轮换为 `[1, 4, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L240)

<a id="rule-33642ce0a9289"></a> `test_batch_decode_wrapper_cute_dsl_backend`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L243)

<a id="rule-59433e9ffc524"></a> `test_batch_decode_wrapper_cute_dsl_backend`。测试把 `'kv_len'` 轮换为 `[129, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L241)

<a id="rule-5425e22c50148"></a> `test_batch_decode_wrapper_cute_dsl_backend`。测试把 `'page_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L242)

<a id="rule-f1cd226266ed7"></a> `test_batch_decode_wrapper_cute_dsl_hnd`。测试把 `'batch_size'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L296)

<a id="rule-21b6c778f9961"></a> `test_batch_decode_wrapper_cute_dsl_hnd`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L299)

<a id="rule-f4498896a38aa"></a> `test_batch_decode_wrapper_cute_dsl_hnd`。测试把 `'kv_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L297)

<a id="rule-20e6bb591daeb"></a> `test_batch_decode_wrapper_cute_dsl_hnd`。测试把 `'page_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L298)

<a id="rule-9cde9bed40fac"></a> `test_batch_decode_wrapper_cute_dsl_rejects_unsupported`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L659)

<a id="rule-5ef4fad2c1cf8"></a> `test_batch_decode_wrapper_cute_dsl_return_lse`。测试把 `'batch_size'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L767)

<a id="rule-ab19073bcafe7"></a> `test_batch_decode_wrapper_cute_dsl_return_lse`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L770)

<a id="rule-9628f5a1c30d4"></a> `test_batch_decode_wrapper_cute_dsl_return_lse`。测试把 `'kv_len'` 轮换为 `[129, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L768)

<a id="rule-bc70d593c2e1b"></a> `test_batch_decode_wrapper_cute_dsl_return_lse`。测试把 `'page_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L769)

<a id="rule-7fc3a987df548"></a> `test_batch_decode_wrapper_cute_dsl_skip_softmax`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L627)

<a id="rule-3323d77bf3797"></a> `test_batch_decode_wrapper_cute_dsl_skip_softmax_per_cta`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L568)

<a id="rule-f52cadffde206"></a> `test_batch_decode_wrapper_cute_dsl_speculative`。测试把 `'batch_size'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L357)

<a id="rule-fc59defc923c1"></a> `test_batch_decode_wrapper_cute_dsl_speculative`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L361)

<a id="rule-cdf441ce2625b"></a> `test_batch_decode_wrapper_cute_dsl_speculative`。测试把 `'kv_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L358)

<a id="rule-3d1c7091d0e52"></a> `test_batch_decode_wrapper_cute_dsl_speculative`。测试把 `'page_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L359)

<a id="rule-f1dc92849914e"></a> `test_batch_decode_wrapper_cute_dsl_speculative`。测试把 `'q_len_per_req'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L360)

<a id="rule-5d755affcb870"></a> `test_batch_decode_wrapper_cute_dsl_v_scale`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L491)

<a id="rule-0da0166ff87b1"></a> `test_binary_ops`。断言要求 `torch.equal(out, expected)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/test/examples/CuTeDSL/test_math.py#L109)

<a id="rule-a53ed5e07acbd"></a> `test_binary_ops`。断言要求 `torch.equal(out, expected)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/test_math.py#L117)

<a id="rule-5041c02ac26fc"></a> `test_block_sparse_bwd_deterministic`。断言要求 `torch.equal(dk, dk0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2217)

<a id="rule-e5c5cab124561"></a> `test_block_sparse_bwd_deterministic`。断言要求 `torch.equal(dq, dq0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2216)

<a id="rule-e9ea706f318fc"></a> `test_block_sparse_bwd_deterministic`。断言要求 `torch.equal(dv, dv0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2218)

<a id="rule-fe12ad847918f"></a> `test_block_sparse_bwd_deterministic`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2098)

<a id="rule-e8274d7962699"></a> `test_block_sparse_bwd_deterministic`。测试把 `'mask_name,window_size'` 轮换为 `[('block_diagonal', None), ('causal', None), ('sliding_window', 256), ('document', None)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2088)

<a id="rule-0e345e714947c"></a> `test_block_sparse_bwd_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(256, 256), (512, 512), (383, 769)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2087)

<a id="rule-39cc55539943d"></a> `test_block_sparse_bwd_deterministic`。测试把 `'spt'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2097)

<a id="rule-918ca07d1b3dd"></a> `test_block_sparse_splitkv_matches_unsplit`。断言要求 `torch.allclose(lse_split, lse_unsplit, atol=0.002, rtol=0.002)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2467)

<a id="rule-160319fc6cde1"></a> `test_block_sparse_splitkv_oversplit_sparse_blocks`。断言要求 `torch.allclose(out_split, out_unsplit, atol=0.004, rtol=0.004)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2534)

<a id="rule-014c83efc343a"></a> `test_block_sparse_splitkv_oversplit_sparse_blocks`。断言要求 `torch.isfinite(out_split).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2533)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
