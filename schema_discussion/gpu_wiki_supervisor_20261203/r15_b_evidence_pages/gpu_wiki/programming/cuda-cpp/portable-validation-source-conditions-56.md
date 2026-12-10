# PORTABLE · 输入与测试条件（56）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2fb5237be5de2"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （（`op.act_type` 等于 `e2m1`） 或 （`op.weight_type` 等于 `e2m1`）） 且 （（`op.arch` 等于 `100`） 且 （`op.epi_schedule` 等于 `EpilogueScheduleType.PtrArrayNoSmemWarpSpecialized1Sm`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L408)

<a id="rule-b050db71c9bbe"></a> `is_gemm_op_valid_sm100`。返回 `False` 的分支条件为 （（`op.act_type` 等于 `e2m1`） 或 （`op.weight_type` 等于 `e2m1`）） 且 （（`tile_n` 不属于 `[64, 128, 256]`） 或 （`tile_m` 不等于 `128`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L402)

<a id="rule-0eab41df4d15a"></a> `is_gfx11`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L34)

<a id="rule-9528a2c26dca3"></a> `is_gfx11`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L34)

<a id="rule-ae90ebf02eec6"></a> `is_gfx12`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L42)

<a id="rule-b8fded0e66887"></a> `is_gfx12`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L42)

<a id="rule-f917cd53e5ac8"></a> `is_gfx1x`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L50)

<a id="rule-57851d85ab441"></a> `is_gfx1x`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L50)

<a id="rule-11663a6bec80f"></a> `is_grouped_gemm_op_valid`。返回 `False` 的分支条件为 `op.epi_tag` 不等于 `TrtLlm_EpilogueTag.epilogue_op_default`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L464)

<a id="rule-065230afabef2"></a> `is_grouped_gemm_op_valid`。返回 `False` 的分支条件为 `op.mainloop_schedule` 不属于 `[KernelScheduleType.TmaWarpSpecializedCooperative, KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L476)

<a id="rule-1e58a663996e1"></a> `is_grouped_gemm_op_valid`。返回 `False` 的分支条件为 以下条件不成立（`is_gemm_op_valid(op)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L461)

<a id="rule-9ccb0fd709022"></a> `is_grouped_gemm_op_valid`。返回 `False` 的分支条件为 （`op.epi_schedule` 对象不同于 `None`） 且 （`op.epi_schedule` 不等于 `EpilogueScheduleType.NoSmemWarpSpecialized`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L470)

<a id="rule-2dfbbef16338f"></a> `is_kernel_spec_valid`。返回 `False` 的分支条件为 （`kspec.alibi`） 且 （`kspec.enable_attn_logit_softcapping`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L336)

<a id="rule-e031b5243f09c"></a> `is_mnnvl_fabric_supported`。返回 `False` 的分支条件为 `fabric_handle_supported` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mnnvl.py#L890)

<a id="rule-42d1efd4daf65"></a> `is_profile_command`。返回 `False` 的分支条件为 `index` 对象是 `None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_syntax.py#L367)

<a id="rule-c01ee9c6140fe"></a> `is_profile_command`。返回 `False` 的分支条件为 `opaque`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_syntax.py#L362)

<a id="rule-f0753b380fd49"></a> `is_profile_command`。返回 `True` 的分支条件为 `_python_script_index(command, 'profile_driver.py')` 对象不同于 `None`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_syntax.py#L364)

<a id="rule-d1a698eff2ddb"></a> `is_profile_command`。返回 `True` 的分支条件为 （`Path(executable).name` 等于 `'profile_driver.py'`） 或 （`executable` 属于 `wrappers`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_syntax.py#L384)

<a id="rule-e0d66b0c51b2e"></a> `is_profile_command`。返回 `True` 的分支条件为 （（`frontend` 对象不同于 `None`） 且 （（`frontend` 不等于 `'nsys'`） 或 （（`index + 1` 小于 `len(command)`） 且 （`command[index + 1]` 等于 `'profile'`）））） 且 （`_python_script_index(command[nested_index:], 'profile_driver.py')` 对象不同于 `None`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_syntax.py#L380)

<a id="rule-e34246f341c81"></a> `is_sm100_family`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_moe_deepseek.py#L77)

<a id="rule-3a7010ce84fe3"></a> `is_sm100_family`。返回 `False` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_moe_deepseek.py#L76)

<a id="rule-3d72e87362016"></a> `is_sm120_family`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L48)

<a id="rule-3e8c397ab09d0"></a> `is_sm120_family`。返回 `False` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L47)

<a id="rule-4251fed947b5b"></a> `is_sm12x_supported`。返回 `False` 的分支条件为 `major` 不等于 `12`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L599)

<a id="rule-2a3a7034744c9"></a> `is_unsafe_target_command`。返回 `False` 的分支条件为 （`is_test_kernel_command(command)`） 或 （`is_profile_command(command)`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_syntax.py#L406)

<a id="rule-00f2dd5f03cb4"></a> `kda_decode`。抛出 `ValueError` 的分支条件为 `(非（h0_source is None）) and (h0_source.dim() == 4 and h0_source.shape[1] == HV) and (state_layout == 'kv') and (h0_source.shape[2:] != (K, V))`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1966)

<a id="rule-ad4fcf6eb0997"></a> `kda_decode`。抛出 `ValueError` 的分支条件为 `(非（h0_source is None）) and (h0_source.dim() == 4 and h0_source.shape[1] == HV) and (非（state_layout == 'kv'）) and (h0_source.shape[2:] != (V, K))`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1973)

<a id="rule-cf1d3a590ad3e"></a> `kda_decode`。断言要求 `K` 等于 `TILE_K`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1920)

<a id="rule-f2db9d7083502"></a> `kda_decode`。断言要求 `V % TILE_V_SMALL` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1921)

<a id="rule-3bac3a5b68314"></a> `kda_decode`。断言要求 `V % TILE_V` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1922)

<a id="rule-e0dfa1e145041"></a> `kda_decode`。断言要求 `V // TILE_V_SMALL % num_blocks_per_state_small` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1924)

<a id="rule-0ff946c542780"></a> `kda_decode`。分支 `非（scale is None）`。断言要求 `scale` 大于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1893)

<a id="rule-0b7c75e84978e"></a> 入口要求 `ku::_check_optional_tensor(tensor, [&](const at::Tensor& t) { return t.dim() == (ndim); })` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/supplemental/torch_tensors.h#L59)

<a id="rule-264c823285b60"></a> 入口要求 `ku::_check_optional_tensor(tensor, [&](const at::Tensor& t) { return t.sizes() == torch::IntArrayRef({__VA_ARGS__}); })` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/supplemental/torch_tensors.h#L62)

<a id="rule-48530f395abd2"></a> 入口要求 `ku::_check_optional_tensor(tensor, [](const at::Tensor& t) { return t.dtype() == (target_dtype); })` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/supplemental/torch_tensors.h#L71)

<a id="rule-8774047b9347e"></a> 入口要求 `ku::_check_optional_tensor(tensor, [](const at::Tensor& t) { return t.is_contiguous(); })` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/supplemental/torch_tensors.h#L65)

<a id="rule-e5efaed08899f"></a> 入口要求 `ku::_check_optional_tensor(tensor, [](const at::Tensor& t) { return t.is_cuda(); })` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/supplemental/torch_tensors.h#L56)

<a id="rule-88bfa69f303dd"></a> `l2_promote`。断言要求 `pValue.contents.value` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/callbacks/gpu_affinity.py#L18)

<a id="rule-01420c7145da8"></a> `linear_attention_decode`。抛出 `NotImplementedError` 的分支条件为 `k_dim_block` 大于 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L629)

<a id="rule-302511d0e5357"></a> `linear_attention_decode`。断言要求 `s.shape[0] % H` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L639)

<a id="rule-69b8845bdb331"></a> `load`。抛出 `ValueError` 的分支条件为 `cubin_name` 不属于 `KERNEL_MAP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L958)

<a id="rule-b5d1b2e5c871d"></a> `load`。断言要求 `path.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L965)

<a id="rule-e78ef9be80d80"></a> `load_all`。断言要求 `path.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L950)

<a id="rule-a67c2da7b1e50"></a> `m_grouped_fp8_gemm_nt_masked`。断言要求 `major_a` 等于 `major_b` 等于 `MajorTypeAB.KMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1553)

<a id="rule-e72c5b1391dab"></a> `m_grouped_fp8_gemm_nt_masked`。断言要求 `masked_m.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1554)

<a id="rule-5f410ce412184"></a> `m_grouped_fp8_gemm_nt_masked_static_kwargs_gen`。分支 `num_groups > 1`。断言要求 `m % block_m` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L1197)

<a id="rule-ea935584f5072"></a> `main`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L2298)

<a id="rule-5bd30a7dc95d1"></a> `main`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L786)

<a id="rule-8077118bc0874"></a> `main`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_flash_mla_dense_decoding.py#L201)

<a id="rule-88e2fe7f627aa"></a> `main`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1866)

<a id="rule-6e2b638de5bf0"></a> `main`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L738)

<a id="rule-99fc34a6f813f"></a> `main`。抛出 `RuntimeError` 的分支条件为 （`args.redux`） 且 （`args.redux_op` 属于 `F32_REDUX_OP_SET`） 且 （以下条件不成立（`supports_f32_credux`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L753)

<a id="rule-04224bb546672"></a> `main`。抛出 `SystemExit` 的分支条件为 （`is_cutedsl`） 且 （`fallback`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L1448)

<a id="rule-00e0c658611d7"></a> `main`。抛出 `SystemExit` 的分支条件为 （以下条件不成立（`fallback`）） 且 （以下条件不成立（`args.forward`）） 且 （以下条件不成立（`args.backward`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L1467)

<a id="rule-980e85448159a"></a> `main`。抛出 `ValueError` 的分支条件为 `args.data_bytes` 小于 `min_data`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1921)

<a id="rule-25b6afdb96e24"></a> `main`。抛出 `ValueError` 的分支条件为 `args.iterations` 不超过 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L745)

<a id="rule-0f91393d696ad"></a> `main`。抛出 `ValueError` 的分支条件为 `args.ops_per_iter` 不超过 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L743)

<a id="rule-1f6e0489ee1e6"></a> `main`。抛出 `ValueError` 的分支条件为 `args.warps_per_block` 不超过 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1870)

<a id="rule-73e852896357e"></a> `main`。抛出 `ValueError` 的分支条件为 `max_footprint` 大于 `launch_smem_bytes`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L781)

<a id="rule-f2e4144799d37"></a> `main`。抛出 `ValueError` 的分支条件为 以下条件不成立（`cases`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L789)

<a id="rule-e5af085d5ea8f"></a> `main`。抛出 `ValueError` 的分支条件为 （`args.iterations` 不超过 `0`） 或 （`args.warmup` 小于 `0`） 或 （`args.repeats` 不超过 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1868)

<a id="rule-b0659ceb10a83"></a> `main`。抛出 `ValueError` 的分支条件为 （`args.shuffles_per_op` 小于 `0`） 或 （`args.reduxes_per_op` 小于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L747)

<a id="rule-44ba54d7426f8"></a> `main`。抛出 `ValueError` 的分支条件为 （`args.threads % WARP_SIZE` 不等于 `0`） 或 （`args.threads` 小于 `WARP_SIZE`） 或 （`args.threads` 大于 `1024`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L741)

<a id="rule-748967a10f558"></a> `main`。抛出 `ValueError` 的分支条件为 （`value` 不超过 `0`） 或 （`value % 4` 不等于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1897)

<a id="rule-4e5cd9b444923"></a> `main`。断言要求 `code` 等于 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L794)

<a id="rule-e7a775396af56"></a> `main`。断言要求 `expected.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/example_cuda_graph.py#L101)

<a id="rule-a1cc7aa303ead"></a> `main`。断言要求 `expected.stat().st_mtime_ns` 等于 `mtime_after_warmup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/example_cuda_graph.py#L116)

<a id="rule-41732361dc980"></a> `main`。断言要求 `expected.stat().st_mtime_ns` 等于 `mtime_after_warmup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/example_cuda_graph.py#L125)

<a id="rule-49831d21a029a"></a> `main`。断言要求 `num_recv_tokens` 大于 `0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L347)

<a id="rule-bd1335c0a6e70"></a> `main`。断言要求 （`HV` 至少为 `H`） 且 （`HV % H` 等于 `0`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_chunk_delta_h.py#L468)

<a id="rule-817dea5329369"></a> `main`。断言要求 （`HV` 至少为 `H`） 且 （`HV % H` 等于 `0`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_fwd_o.py#L442)

<a id="rule-47049aca5eb68"></a> `main`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1872)

<a id="rule-5f9b65eccacec"></a> `main`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L757)

<a id="rule-11f78a3c906fd"></a> `main`。返回 `False` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_lightning_attn.py#L649)

<a id="rule-edc2b92b64afd"></a> `main`。分支 `gather_kv_length is not None`。断言要求 `gather_kv_length` 不超过 `seqlen`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_attn.py#L458)

<a id="rule-d1bdd81454d17"></a> `main`。分支 `page_size is not None`。断言要求 `seqlen % page_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/benchmark_attn.py#L365)

<a id="rule-2269a647efa25"></a> `main`。分支 `page_size is not None`。断言要求 `seqlen % page_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_attn.py#L449)

<a id="rule-a10d4d87feee6"></a> `major_check`。断言要求 `t.dim()` 属于 `(2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L95)

<a id="rule-a4370a73af6e8"></a> `major_check`。断言要求 （`t.stride(-2)` 等于 `1`） 或 （`t.stride(-1)` 等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L100)

<a id="rule-c158523dfc82a"></a> `major_check`。分支 `t.dim() == 3`。断言要求 `t.stride(0)` 等于 `t.size(-2) * t.size(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L97)

<a id="rule-f9ab7b2b68e5d"></a> `make_aligned_i32_buffer`。抛出 `RuntimeError` 的分支条件为 `data.data_ptr() % LINE_BYTES` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1513)

<a id="rule-91a63c1aa126f"></a> `make_aligned_i32_buffer`。抛出 `ValueError` 的分支条件为 `num_bytes % 4` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1507)

<a id="rule-007652ce193f6"></a> `make_config`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm_epilogues.py#L46)

<a id="rule-6dd2c1cbd0d5f"></a> `make_tma_2d_desc`。分支 `swizzle_mode != 0`。断言要求 `swizzle_mode % t.element_size()` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L668)

<a id="rule-f66d317e6b327"></a> `make_tma_a_desc`。分支 `num_groups > 1`。断言要求 `major_type` 等于 `MajorTypeAB.KMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L691)

<a id="rule-fc426cce2de1d"></a> `make_tma_cd_desc`。断言要求 `major_type` 等于 `MajorTypeCD.NMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L746)

<a id="rule-967c390c68539"></a> `make_tma_sf_desc`。断言要求 `major_type` 等于 `MajorTypeAB.MNMajor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L772)

<a id="rule-ba3a58d6edd63"></a> `make_tma_sf_desc`。断言要求 `swizzle_mode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L775)

<a id="rule-1b7bec19c8469"></a> `make_tma_xd_desc`。断言要求 `len(gmem_strides)` 等于 `num_dims - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L635)

<a id="rule-b18cdd246f672"></a> `make_tma_xd_desc`。断言要求 `len(smem_dims)` 等于 `num_dims`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L636)

<a id="rule-9b6acdc244587"></a> `merge_fwd`。断言要求 `hm.dtype` 等于 `torch.float32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L498)

<a id="rule-0c0b6397b2eb8"></a> `mm_fp8`。抛出 `ValueError` 的分支条件为 `(非（backend == 'trtllm_low_latency'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4031)

<a id="rule-7f1d9552f7599"></a> `mm_fp8`。抛出 `ValueError` 的分支条件为 `(非（backend == 'trtllm_low_latency'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4070)

<a id="rule-210d0169fc39a"></a> `mm_fp8`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.device != a.device)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4059)

<a id="rule-35dd1b1869e5d"></a> `mm_fp8`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.dtype not in supported_out_dtypes)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4050)

<a id="rule-fafe990672c9b"></a> `mm_fp8`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.shape != (a.shape[0], b.shape[1]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4055)

<a id="rule-3411e9d1b5d60"></a> `mm_fp8`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out_dtype is not None and out.dtype != out_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4063)

<a id="rule-6708de105a7f8"></a> `mm_fp8`。抛出 `ValueError` 的分支条件为 （`out` 对象是 `None`） 且 （`out_dtype` 不属于 `supported_out_dtypes`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4039)

<a id="rule-9a06a4e4fb85d"></a> `mm_mxfp8`。断言要求 `a.ndim` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5005)

<a id="rule-358f76eb6920b"></a> `mm_mxfp8`。断言要求 `a.shape[1]` 等于 `b.shape[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5007)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
