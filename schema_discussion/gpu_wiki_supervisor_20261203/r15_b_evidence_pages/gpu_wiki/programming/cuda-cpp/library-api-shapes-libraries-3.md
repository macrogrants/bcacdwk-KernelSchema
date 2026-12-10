# 接口的参数、形状和实际转调（3）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-72a040bcb5c38f"></a> `key_mapping_attn(key)`：该函数显式返回 key。 [gpt.py，1045](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L1045)

<a id="source-9425a2e10be57d"></a> `from_pretrained(cls,model_name,config)`：该函数显式返回 model。 [gpt.py，329](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L329)

<a id="source-ada104cfc16c33"></a> `forward(self,input_ids,position_ids,inference_params)`：该函数显式返回 hidden_states。 [gpt.py，514](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L514)

<a id="source-9ac51c00748195"></a> `shard_state_dict_tp(state_dict,config,world_size,rank)`：该函数显式返回 state_dict。 [gpt.py，698](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L698)

<a id="source-781596ecc239de"></a> `combine_state_dicts_tp(state_dicts,config)`：该函数显式返回 state_dict。 [gpt.py，814](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L814)

<a id="source-83f93eea56d60e"></a> 入口 `remap_state_dict_hf_gpt2(state_dict,config)` 转调 key_mapping_attn。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gpt.py，930](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L930)

<a id="source-925c2ad0d9882f"></a> `key_mapping_ln(key)`：该函数显式返回 key。 [gpt.py，946](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L946)

<a id="source-36307e59edac50"></a> `key_mapping_mlp(key)`：该函数显式返回 key。 [gpt.py，960](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L960)

<a id="source-073b6fb2dadd83"></a> `key_mapping_attn(key)`：该函数显式返回 key。 [gpt.py，975](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L975)

<a id="source-32c31efe9fb168"></a> 入口 `remap_state_dict_megatron(state_dict,config)` 转调 key_mapping_attn。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gpt.py，987](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L987)

<a id="source-cfb4f34d25306b"></a> `key_mapping_transformer(key)`：该函数显式返回 key。 [gpt.py，988](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L988)

<a id="source-752fe247c4380e"></a> `backward(ctx,grad_output)`：该函数显式返回 (tmp, tmp)。 [activations.py，45](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/activations.py#L45)

<a id="source-2635fb5b6d2a69"></a> `backward(ctx,grad_output)`：该函数显式返回 tmp。 [activations.py，82](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/activations.py#L82)

<a id="source-463f05f67274e0"></a> 入口 `backward(ctx,do,dlse)` 转调 _flash_attn_varlen_backward。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，356](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L356)

<a id="source-57a465916e9538"></a> `merge_states(v,s)`：该函数显式返回 (v_merged, s_merged)。 [cascade.py，170](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L170)

<a id="source-a0833547e1132c"></a> `_fake_merge_states(v,s)`：该函数显式返回 (v_merged, s_merged)。 [cascade.py，217](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L217)

<a id="source-4e49379a3df09b"></a> `merge_state(v_a,s_a,v_b,s_b)`：该函数显式返回 (v_merged, s_merged)。 [cascade.py，42](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L42)

<a id="source-bfef5247e25e31"></a> 入口 `begin_forward(self,unique_kv_indptr,unique_kv_indices,unique_kv_last_page_len,num_qo_heads,num_kv_heads,head_dim,page_size,data_ty` 转调 self._batch_decode_wrapper.begin_forward。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cascade.py，685](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L685)

<a id="source-12d38ed7f7bb53"></a> 入口 `begin_forward(self,qo_indptr,paged_kv_indptr,paged_kv_indices,paged_kv_last_page_len,num_qo_heads,num_kv_heads,head_dim,page_size)` 转调 self._batch_prefill_wrapper.begin_forward。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cascade.py，950](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L950)

<a id="source-c62ff5e67120fb"></a> `_fake_merge_state(v_a,s_a,v_b,s_b)`：该函数显式返回 (v, s)。 [cascade.py，99](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L99)

<a id="source-aceffcbeef7cad"></a> `__getattr__(name)`：该函数显式返回 all_gather_matmul。 [__init__.py，79](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/__init__.py#L79)

<a id="source-cfb4de76f764f1"></a> `_has_modular_only_feature(kwargs)`：该函数显式返回 name。 [mla_dispatch.py，50](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_dispatch.py#L50)

<a id="source-811d4dce73accb"></a> `_resolve_impl()`：该函数显式返回 requested。 [mla_dispatch.py，59](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_dispatch.py#L59)

<a id="source-d5aa89e1ae48e0"></a> `build_fi_trace_fn(spec)`：该函数显式返回 fi_trace, result。 [fi_trace.py，97](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fi_trace.py#L97)

<a id="source-52c2d797caa831"></a> 入口 `forward(self,inputs,tactic,do_preparation)` 转调 self._inner.forward。静态转调只能确定调用链，不证明一次指定输入实际运行。 [runners.py，211](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/runners.py#L211)

<a id="source-74816c70ec565c"></a> 入口 `forward(self,inputs,tactic,do_preparation)` 转调 self._inner.forward。静态转调只能确定调用链，不证明一次指定输入实际运行。 [runners.py，70](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/runners.py#L70)

<a id="source-9d7c97cc5278fd"></a> `flashinfer_api(func)`：该函数显式返回 func。 [gdn_decode.py，50](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L50)

<a id="source-13b222e3cff3a7"></a> `_get_bgmv_moe_csrc_dir()`：该函数显式返回 standard_path, dev_path。 [bgmv_moe.py，26](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/bgmv_moe.py#L26)

<a id="source-2492884b3a11c9"></a> `gen_bgmv_moe_module()`：该函数显式返回 spec。 [bgmv_moe.py，56](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/bgmv_moe.py#L56)

<a id="source-8bc3bc0d44ed01"></a> 入口 `gen_mixed_comm_module()` 转调 kernel_dict.items, compile_dict.items, kernel_inst_templ.render, kernel_dict.keys。静态转调只能确定调用链，不证明一次指定输入实际运行。 [comm.py，57](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/comm.py#L57)

<a id="source-80149615e7835f"></a> `is_valid_mode(mode,use_local_tp,use_inter_tp)`：该函数显式返回 use_local_tp, use_inter_tp。 [comm.py，79](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/comm.py#L79)

<a id="source-08a6d8b0baf80b"></a> `get_system_includes(cuda_home)`：该函数显式返回 system_includes。 [cpp_ext.py，124](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L124)

<a id="source-393c4324825d75"></a> `build_common_cflags(cuda_home,extra_include_dirs)`：该函数显式返回 common_cflags。 [cpp_ext.py，144](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L144)

<a id="source-ad7831456fe71e"></a> `build_cflags(common_cflags,extra_cflags)`：该函数显式返回 cflags。 [cpp_ext.py，170](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L170)

<a id="source-433bd4e9a61367"></a> 入口 `build_cuda_cflags(common_cflags,extra_cuda_cflags)` 转调 get_cuda_version。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cpp_ext.py，189](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L189)

<a id="source-d853acc02fb6b0"></a> 入口 `generate_ninja_build_for_op(name,sources,extra_cflags,extra_cuda_cflags,extra_ldflags,extra_include_dirs,needs_device_linking)` 转调 get_cuda_path, build_cuda_cflags。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cpp_ext.py，238](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L238)

<a id="source-2d3b9f76ba25e8"></a> `_get_glibcxx_abi_build_flags()`：该函数显式返回 glibcxx_abi_cflags。 [cpp_ext.py，40](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L40)

<a id="source-7cecea2d071bd4"></a> `get_cuda_path()`：该函数显式返回 cuda_home。 [cpp_ext.py，48](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L48)

<a id="source-1bae35daa5c5b6"></a> 入口 `get_cuda_version()` 转调 get_cuda_path。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cpp_ext.py，68](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L68)

<a id="source-948789a9f91a78"></a> 入口 `is_cuda_version_at_least(version_str)` 转调 get_cuda_version。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cpp_ext.py，90](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/cpp_ext.py#L90)

<a id="source-50cff726a9749b"></a> `_find_libnccl()`：该函数显式返回 c。 [__init__.py，36](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/moe_ep/nccl_ep/__init__.py#L36)

<a id="source-ba7c9d1b7bc533"></a> `_find_nixl_lib_dir()`：该函数显式返回 candidate。 [__init__.py，49](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/moe_ep/nixl_ep/__init__.py#L49)

<a id="source-acaa9da852931d"></a> `get_batch_indices_positions(append_indptr,seq_lens,nnz,batch_indices,positions)`：该函数显式返回 (batch_indices, positions)。 [page.py，128](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/page.py#L128)

<a id="source-781304807b0d53"></a> 入口 `append_paged_mla_kv_cache(append_ckv,append_kpe,batch_indices,positions,ckv_cache,kpe_cache,kv_indices,kv_indptr,kv_last_page_len)` 转调 _append_paged_mla_kv_cache_kernel。静态转调只能确定调用链，不证明一次指定输入实际运行。 [page.py，230](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/page.py#L230)

<a id="source-7a927dc830802a"></a> 入口 `append_paged_kv_cache(append_key,append_value,batch_indices,positions,paged_kv_cache,kv_indices,kv_indptr,kv_last_page_len,kv_layo` 转调 _check_kv_layout, _append_paged_kv_cache_kernel。静态转调只能确定调用链，不证明一次指定输入实际运行。 [page.py，280](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/page.py#L280)

<a id="source-2bd721841ea59a"></a> `decode_tag(tag,num_blocks,num_groups)`：该函数显式返回 (block_idx, group_idx, event_idx, event_type, sm_id)。 [__init__.py，34](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/profiler/__init__.py#L34)

<a id="source-0968ad56d4f60c"></a> `__getattr__(name)`：该函数显式返回 value。 [__init__.py，64](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/__init__.py#L64)

<a id="source-634848133da679"></a> 入口 `get_quantization_module()` 转调 gen_quantization_module。静态转调只能确定调用链，不证明一次指定输入实际运行。 [packbits.py，28](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/packbits.py#L28)

<a id="source-f139a7aeb90439"></a> 入口 `_packbits(x,bitorder)` 转调 get_quantization_module。静态转调只能确定调用链，不证明一次指定输入实际运行。 [packbits.py，33](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/packbits.py#L33)

<a id="source-7f607e9dea4ad4"></a> 入口 `segment_packbits(x,indptr,bitorder)` 转调 get_quantization_module。静态转调只能确定调用链，不证明一次指定输入实际运行。 [packbits.py，82](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/packbits.py#L82)

<a id="source-2595f9c7049ef8"></a> `entry_source(self)`：该函数显式返回 src。 [solution.py，207](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/solution.py#L207)

<a id="source-c081dd47f4c3e2"></a> `__eq__(self,other)`：该函数显式返回 NotImplemented。 [solution.py，272](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/solution.py#L272)

<a id="source-97167f3d447c71"></a> `_resolve_input(desc,namespace)`：该函数显式返回 val。 [adapt.py，60](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace_apply/adapt.py#L60)

<a id="source-0312cb74654afa"></a> `_cache_base()`：该函数显式返回 path。 [python.py，36](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace_apply/loaders/python.py#L36)

<a id="source-9296f27d843a20"></a> `_safe_relpath(out,rel)`：该函数显式返回 target。 [python.py，55](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace_apply/loaders/python.py#L55)

<a id="source-7b8aac1f7ec12e"></a> `run()`：该函数显式返回 o_gpu。 [benchmark_attn.py，139](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L139)

<a id="source-f1e6a62767d094"></a> `cudnn_spda_bwd_setup(q,k,v,o,g,lse,causal,window_size_left)`：该函数显式返回 run, (dq_gpu, dk_gpu, dv_gpu)。 [benchmark_attn.py，146](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L146)

<a id="source-fcd9069fbfa413"></a> `run()`：该函数显式返回 (dq_gpu, dk_gpu, dv_gpu)。 [benchmark_attn.py，208](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L208)

<a id="source-3ac2f9316b9652"></a> `cudnn_spda_setup(q,k,v,causal,window_size_left)`：该函数显式返回 run, o_gpu。 [benchmark_attn.py，91](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L91)

<a id="source-20017acf3a8a86"></a> `_discover_modules()`：该函数显式返回 modules。 [__init__.py，12](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/__init__.py#L12)

<a id="source-ea1f98a73afaba"></a> 在本实现 `append`。绑定 append_impl（剩余模板参数见原行）。 [meta.h，100](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L100)

<a id="source-b728c85574c348"></a> 在本实现 `append_n`。绑定 for_n（剩余模板参数见原行）。 [meta.h，106](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L106)

<a id="source-b615186ba95e9d"></a> 在本实现 `type`。绑定 type_list（剩余模板参数见原行）。 [meta.h，29](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L29)

<a id="source-9a3eb6b5594675"></a> 在本实现 `type`。绑定 type_list（剩余模板参数见原行）。 [meta.h，34](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L34)

<a id="source-97ab2e4d1e0e30"></a> 在本实现 `type`。绑定 rotl_impl（剩余模板参数见原行）。 [meta.h，39](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L39)

<a id="source-3eb7b24483eaef"></a> 在本实现 `rotl`。绑定 rotl_impl（剩余模板参数见原行）。 [meta.h，43](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L43)

<a id="source-498f209307af12"></a> 在本实现 `type`。绑定 for_n_impl（剩余模板参数见原行）。 [meta.h，51](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L51)

<a id="source-0be130b86aa0e4"></a> 在本实现 `type`。绑定 Fn（剩余模板参数见原行）。 [meta.h，56](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L56)

<a id="source-9cd6b7570f5526"></a> 在本实现 `type`。绑定 T（剩余模板参数见原行）。 [meta.h，61](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L61)

<a id="source-23b515befd5680"></a> 在本实现 `for_n`。绑定 for_n_impl（剩余模板参数见原行）。 [meta.h，65](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L65)

<a id="source-35e1fafa3c8157"></a> 在本实现 `type`。绑定 Fn（剩余模板参数见原行）。 [meta.h，76](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L76)

<a id="source-75f42bdd53f6d3"></a> 在本实现 `type`。绑定 bound（剩余模板参数见原行）。 [meta.h，80](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L80)

<a id="source-84134565130adf"></a> 在本实现 `bind_last`。绑定 bind_last_impl（剩余模板参数见原行）。 [meta.h，84](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L84)

<a id="source-2f1d3777b0b011"></a> 在本实现 `type`。绑定 type_list（剩余模板参数见原行）。 [meta.h，91](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L91)

<a id="source-f4039e2fa71fc5"></a> 在本实现 `type`。绑定 type_list（剩余模板参数见原行）。 [meta.h，96](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/meta.h#L96)

<a id="source-5f63f5ba756a2b"></a> 在本实现 `difference_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，31](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L31)

<a id="source-0a869655a455b1"></a> 在本实现 `value_type`。绑定 long（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，32](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L32)

<a id="source-f66d0ad42adf0e"></a> 在本实现 `difference_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，46](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L46)

<a id="source-da48ca0257dd4e"></a> 在本实现 `value_type`。绑定 long（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，47](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L47)

<a id="source-9ff71b5c578e8f"></a> 在本实现 `difference_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，63](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L63)

<a id="source-adefef2c95d35a"></a> 在本实现 `value_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，64](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L64)

<a id="source-a3f56c7b24156a"></a> 在本实现 `difference_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，78](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L78)

<a id="source-98259e46b76acc"></a> 在本实现 `value_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，79](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L79)

<a id="source-9cb5e74f122ac4"></a> 在本实现 `difference_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，95](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L95)

<a id="source-36b39bc184c865"></a> 在本实现 `value_type`。绑定 int（剩余模板参数见原行）。 [iterator_traits_cpp17_iterators.h，96](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/iterator_traits_cpp17_iterators.h#L96)

[返回接口的参数、形状和实际转调（3）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
