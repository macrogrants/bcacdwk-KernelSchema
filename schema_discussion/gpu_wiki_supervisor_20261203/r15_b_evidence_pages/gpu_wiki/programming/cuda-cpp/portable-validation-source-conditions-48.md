# PORTABLE · 输入与测试条件（48）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fd87ec0c4e0df"></a> `TupleEmitter.emit`。抛出 `ValueError` 的分支条件为 `(非（isinstance(py_tuple, int)）) and (非（isinstance(py_tuple, tuple)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L65)

<a id="rule-79dd18fad5094"></a> `WarpMmaTF32Op.__post_init__`。抛出 `ValueError` 的分支条件为 `self.shape_mnk` 不等于 `(16, 8, 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L24)

<a id="rule-ffec1b0dc9cfb"></a> `_FFPAAttnFunc.backward`。分支 `not use_aten_small_d_forward；isinstance(meta.backward_meta, TritonBackend)`。断言要求 `backward_meta.backward`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L860)

<a id="rule-e7882124bff26"></a> `_FFPAAttnFunc.backward`。分支 `not use_aten_small_d_forward；非（isinstance(meta.backward_meta, TritonBackend)）；非（isinstance(meta.backward_meta, CuTeDSLBackend)）`。断言要求 `isinstance(meta.backward_meta, SDPABackend)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L901)

<a id="rule-679c2df69df4c"></a> `_FFPAAttnFunc.forward`。分支 `非（use_aten_small_d_forward）；isinstance(meta.forward_meta, CUDABackend)`。断言要求 `_ffpa_attn_forward_cuda` 对象不同于 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L771)

<a id="rule-30336513ac5cf"></a> `_FFPAAttnFunc.forward`。分支 `非（use_aten_small_d_forward）；非（isinstance(meta.forward_meta, CUDABackend)）；isinstance(meta.forward_meta, TritonBackend)`。断言要求 `forward_meta.forward`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L790)

<a id="rule-061ce1bb55815"></a> `_ScaleByComplex.__call__`。断言要求 `mO.element_type` 对象是 `Complex64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L49)

<a id="rule-44ab0048c0384"></a> `_ScaleByComplex.__call__`。断言要求 `mX.element_type` 对象是 `Complex64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L48)

<a id="rule-01d4f1e9cd711"></a> `_WsSsF16Kernel.__init__`。抛出 `ValueError` 的分支条件为 `(非（N == 64）) and (非（N == 128）)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L249)

<a id="rule-0610d596d94ad"></a> `_WsSsTf32Kernel.run`。断言要求 `K_DIM_TF32` 等于 `8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L224)

<a id="rule-4f4977f340997"></a> `_activation_kwarg`。抛出 `ValueError` 的分支条件为 （`'gated_act_type'` 属于 `sig.parameters`） 且 （`activation_type` 不属于 `_ACTIVATION_TO_GATED_ACT`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L70)

<a id="rule-c1054d0dfad3d"></a> `_active_plot_cases`。抛出 `ValueError` 的分支条件为 `(非（kind == 'speedup'）) and (非（kind == 'tflops'）) and (非（kind == 'all'）)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L419)

<a id="rule-bce0e9bdc9ff3"></a> `_b12x_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `get_cuda_version().major` 小于 `13`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5537)

<a id="rule-d80121766effe"></a> `_b12x_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `real_k % 32` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5551)

<a id="rule-1b11e110dbd74"></a> `_b12x_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `use_8x4_sf_layout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5542)

<a id="rule-60fdc4861438b"></a> `_b12x_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 以下条件不成立（`use_nvfp4`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5544)

<a id="rule-98a4dac34b2ce"></a> `_b12x_gemm_fp4_requirement`。返回 `False` 的分支条件为 （`real_k % 32` 不等于 `0`） 且 （`backend` 不等于 `'b12x'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5550)

<a id="rule-523c4c79a7186"></a> `_b12x_gemm_fp4_runner`。抛出 `ValueError` 的分支条件为 `c_cutlass_dtype` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5871)

<a id="rule-b75caf4a40626"></a> `_backend_allows_small_d`。返回 `False` 的分支条件为 以下条件不成立（`_FFPA_SMALL_HEAD_DIM_MIN` 不超过 `head_dim` 不超过 `_ATEN_SMALL_HEAD_DIM_MAX`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L62)

<a id="rule-290d894a5818c"></a> `_benchmark_rows`。抛出 `SystemExit` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L1376)

<a id="rule-4d583296d9b7f"></a> `_broadcast`。抛出 `NotImplementedError` 的分支条件为 `(len(layout) == 1 and isinstance(new_shape, int)) and (非（old_dim == new_dim）) and (非（old_dim == 1）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_algorithm.py#L258)

<a id="rule-0b37cbc61a7f1"></a> `_broadcast`。抛出 `NotImplementedError` 的分支条件为 `(len(layout) == 1 and isinstance(new_shape, int)) and (非（old_dim == new_dim）) and (非（old_dim == 1）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L258)

<a id="rule-50dbcfae2be6a"></a> `_broadcast`。抛出 `NotImplementedError` 的分支条件为 `(len(layout) == 1 and isinstance(new_shape, int)) and (非（old_dim == new_dim）) and (非（old_dim == 1）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L258)

<a id="rule-ef5a232de9d9f"></a> `_broadcast`。抛出 `NotImplementedError` 的分支条件为 `(len(layout) == 1 and isinstance(new_shape, int)) and (非（old_dim == new_dim）) and (非（old_dim == 1）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L258)

<a id="rule-a4a9ebd35eb1f"></a> `_canonicalize_state_layout`。抛出 `ValueError` 的分支条件为 `normalized` 不属于 `('vk', 'kv')`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1695)

<a id="rule-c134d23a3ac68"></a> `_ceil_to_ue8m0`。断言要求 `x.view(-1).amax().item()` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L235)

<a id="rule-10269d06b9793"></a> `_check_bmm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 `A.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L704)

<a id="rule-13ad9fba6c956"></a> `_check_bmm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 `B.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L708)

<a id="rule-d044008000915"></a> `_check_bmm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.device` 不等于 `A.device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L719)

<a id="rule-4097eb77872dd"></a> `_check_bmm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不等于 `out_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L723)

<a id="rule-a247dd0220168"></a> `_check_bmm_bf16_problem_size`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.shape` 不等于 `expected_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L715)

<a id="rule-5742db4efc712"></a> `_check_bmm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 `A.shape[2]` 不等于 `B.shape[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8737)

<a id="rule-b53caaa8fb303"></a> `_check_bmm_mxfp8_problem_size`。抛出 `ValueError` 的分支条件为 （`A.ndim` 不等于 `3`） 或 （`B.ndim` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8735)

<a id="rule-f6996d2c7455d"></a> `_check_compile_result`。断言要求 `'LDL'` 不属于 `sass`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_cccl_interop.py#L229)

<a id="rule-879a82a56d15d"></a> `_check_compile_result`。断言要求 `'STL'` 不属于 `sass`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_cccl_interop.py#L230)

<a id="rule-e63eb80913851"></a> `_check_cudnn_availability`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`CUDNN_AVAILABLE`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2103)

<a id="rule-b644f13dbc079"></a> `_check_cudnn_fp4_availability`。抛出 `RuntimeError` 的分支条件为 `(major, minor)` 小于 `(1, 13)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2119)

<a id="rule-7765a51fe1ad2"></a> `_check_cudnn_fp4_availability`。抛出 `RuntimeError` 的分支条件为 `backend_version` 小于 `91002`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2132)

<a id="rule-7b11f520fce2b"></a> `_check_cudnn_override_shape_availability`。抛出 `RuntimeError` 的分支条件为 `(major, minor)` 小于 `required_frontend_version`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2180)

<a id="rule-bf58cfb228d96"></a> `_check_cudnn_override_shape_availability`。抛出 `RuntimeError` 的分支条件为 `backend_version` 小于 `92100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2170)

<a id="rule-ca7e1b4f55e01"></a> `_check_cute_dsl_availability`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`is_cute_dsl_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4624)

<a id="rule-6006455d80430"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 `B_q` 不等于 `B_block_table`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L69)

<a id="rule-bb7f0b8c191e3"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 `H` 不等于 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L61)

<a id="rule-2caa7acb5dea5"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 `block_num % (128 / block_size)` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L73)

<a id="rule-b513a3b7c8f71"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 `ckv_kpe_cache.ndim` 不等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L53)

<a id="rule-fd36b174b0a55"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 `kv_len.ndim` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L55)

<a id="rule-d2fa4594d0f81"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 `page_table.ndim` 不等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L57)

<a id="rule-51e3ecc693f2d"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 `q_nope_pe.ndim` 不等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L51)

<a id="rule-ae80d55958f79"></a> `_check_cutlass_shape`。抛出 `ValueError` 的分支条件为 （`D_q` 不等于 `D_ckv`） 或 （`D_q` 不等于 `576`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L63)

<a id="rule-09298eebe3bff"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `(非（allow_sm120_packed_kv and compressed_kv_cache.dtype == torch.uint8）) and (compressed_kv_cache.dtype != query.dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L956)

<a id="rule-a8ddd78861890"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `(非（allow_sm120_packed_kv and compressed_kv_cache.dtype == torch.uint8）) and (非（compressed_kv_cache.dtype != query.dtype）) and (compressed_kv_cache.size(-1) != 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L961)

<a id="rule-a40d7b5ed8cf6"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `(非（allow_sm120_packed_kv and swa_kv_cache.dtype == torch.uint8）) and (swa_kv_cache.dtype != query.dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L932)

<a id="rule-65cc6b00f6d43"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `(非（allow_sm120_packed_kv and swa_kv_cache.dtype == torch.uint8）) and (非（swa_kv_cache.dtype != query.dtype）) and (swa_kv_cache.size(-1) != 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L937)

<a id="rule-793245a6763a3"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `(非（is_varlen_q）) and (max_q_len is not None and max_q_len != q_len_per_request)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L861)

<a id="rule-e47d46b144dc9"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `(非（is_varlen_q）) and (query.ndim != 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L857)

<a id="rule-6fec9cca51706"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `head_dim` 不等于 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L876)

<a id="rule-a0d5c37694a90"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `num_heads` 不属于 `(8, 16, 32, 64, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L878)

<a id="rule-c04c94190ed4c"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `query.dtype` 不属于 `(torch.bfloat16, torch.float8_e4m3fn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L871)

<a id="rule-a02207d97d6a7"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `sparse_indices.device` 不等于 `query.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L893)

<a id="rule-fc596e85d99ba"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `sparse_indices.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L889)

<a id="rule-042cfc49d2af5"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `sparse_indices.ndim` 不等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L898)

<a id="rule-e6cdac287770d"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `sparse_indices.shape[:-1]` 不等于 `sparse_indices_prefix_shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L902)

<a id="rule-a16844d65e67f"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `sparse_indices.size(-1) % 4` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L912)

<a id="rule-1ee5c8fb4a418"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 `sparse_indices.size(-1)` 小于 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L907)

<a id="rule-cbcdd4e0a7dad"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`batch_size` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L835)

<a id="rule-f8c23478ee627"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`cum_seq_lens_q.device` 不等于 `query.device`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L839)

<a id="rule-be6469393f933"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`cum_seq_lens_q.dtype` 不等于 `torch.int32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L826)

<a id="rule-38626c6f2f709"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`cum_seq_lens_q.ndim` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L830)

<a id="rule-a2ab3805ac23d"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`cum_seq_lens_q` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L824)

<a id="rule-6a9122b739547"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`max_q_len` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L850)

<a id="rule-8a696f984597a"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`max_q_len` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L845)

<a id="rule-5da96313545f3"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`is_varlen_q`） 且 （`query.ndim` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L819)

<a id="rule-f766e3936bfac"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （`sparse_indices` 对象是 `None`） 或 （`compressed_kv_cache` 对象是 `None`） 或 （`sparse_topk_lens` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L885)

<a id="rule-21912adad24d9"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （（`_validate_dsv4_sync_checks()`） 且 （`normalized_sparse_lens.numel()` 大于 `0`）） 且 （`invalid_sparse_lens.any().item()`） 且 （`min_sparse_len` 小于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L983)

<a id="rule-43b6e77e9aa74"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （（`_validate_dsv4_sync_checks()`） 且 （`normalized_sparse_lens.numel()` 大于 `0`）） 且 （`invalid_sparse_lens.any().item()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L987)

<a id="rule-4f02a3096c682"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （（`allow_sm120_packed_kv`） 且 （`compressed_kv_cache.dtype` 等于 `torch.uint8`）） 且 （`compressed_kv_cache.size(-1)` 不等于 `584`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L951)

<a id="rule-9b8ce71c2ac62"></a> `_check_dsv4_sparse_mla_inputs`。抛出 `ValueError` 的分支条件为 （（`allow_sm120_packed_kv`） 且 （`swa_kv_cache.dtype` 等于 `torch.uint8`）） 且 （`swa_kv_cache.size(-1)` 不等于 `584`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L927)

<a id="rule-871f8b9a42dd2"></a> `_check_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a.shape[1]` 不等于 `b.shape[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6629)

<a id="rule-4f062dd3d5c2a"></a> `_check_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 （`a.ndim` 不等于 `2`） 或 （`b.ndim` 不等于 `2`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6626)

<a id="rule-af1c9065df1a9"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 `a.dtype` 不等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1406)

<a id="rule-a880bbd3b28ed"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 `b.dtype` 不等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1408)

<a id="rule-c1e519e41dd01"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 `d.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1410)

<a id="rule-aaf0c6fd3971a"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 `get_major_type_cd(d)` 不等于 `MajorTypeCD.NMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1416)

<a id="rule-c2e6f965dbab1"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 `m_indices.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1412)

<a id="rule-49037201ece8e"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 `major_a` 不等于 `MajorTypeAB.KMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1384)

<a id="rule-15f14f8e0984c"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 以下条件不成立（`m_indices.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1389)

<a id="rule-6f8e66896cf84"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 （`m` 不等于 `m_`） 或 （`k` 不等于 `k_`） 或 （`n` 不等于 `n_`） 或 （`m__` 不等于 `m_`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1402)

<a id="rule-9419a88100454"></a> `_check_group_deepgemm_fp8_nt_contiguous_problem_size`。抛出 `ValueError` 的分支条件为 （`must_be_k_major()`） 且 （`major_b` 不等于 `MajorTypeAB.KMajor`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1386)

<a id="rule-0218791367ded"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `RuntimeError` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （`num_groups` 大于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7175)

<a id="rule-2a0fafd52fca3"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.dtype != out_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7158)

<a id="rule-40d51c31db3c3"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.shape != (a.shape[0], n))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7154)

<a id="rule-537a0d64dbd69"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a.dtype` 不属于 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7127)

<a id="rule-685ff61e94cba"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a.shape[1]` 不等于 `k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7165)

<a id="rule-49c0c7a97c8d8"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `a_scale.dtype` 不属于 `[torch.float32]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7131)

<a id="rule-f7b49bd275dce"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b.dtype` 不属于 `[torch.float8_e4m3fn, torch.float8_e5m2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7129)

<a id="rule-81f84b91b3a27"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `b_scale.dtype` 不属于 `[torch.float32]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7133)

<a id="rule-8b4126ff11b32"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `k % 16` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7169)

<a id="rule-676965e72925d"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `m_indptr.dtype` 不属于 `[torch.int32]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7135)

<a id="rule-a7d2c4a977943"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `mma_sm` 不属于 `[1, 2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7141)

<a id="rule-a57f6b2974c14"></a> `_check_group_gemm_fp8_nt_groupwise_problem_size`。抛出 `ValueError` 的分支条件为 `n % 8` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7167)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
