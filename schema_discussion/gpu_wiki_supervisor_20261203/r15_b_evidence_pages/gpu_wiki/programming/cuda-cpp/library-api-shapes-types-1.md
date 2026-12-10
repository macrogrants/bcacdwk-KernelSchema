# 接口的参数、形状和实际转调（1）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-9cfdb13e0e474f"></a> 入口 `bench_groupwise_gemm_fp8_blackwell(m,n,k,in_dtype,out_dtype)` 转调 gemm_fp8_nt_groupwise。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_groupwise_gemm_fp8_blackwell.py，163](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_gemm_fp8_blackwell.py#L163)

<a id="source-587f7c46e75da4"></a> `recurrent_kda_bytes(batch_size,num_q_heads,num_k_heads,num_v_heads,head_size,dtype,seq_len)`：该函数显式返回 total_bytes。 [bench_recurrent_kda.py，73](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_recurrent_kda.py#L73)

<a id="source-a1c6d96b870170"></a> 入口 `benchmark(provider,head_size,rotary_dim,max_position_embeddings,base,is_neox_style,dtype,device,batch_size,seq_len,num_q_heads,num` 转调 np.percentile, rope_forward。静态转调只能确定调用链，不证明一次指定输入实际运行。 [bench_rope.py，153](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_rope.py#L153)

<a id="source-4bfb7f3149b669"></a> 入口 `layernorm_fwd_runner(M,N,provider,dtype_name)` 转调 torch.compile, compiled。静态转调只能确定调用链，不证明一次指定输入实际运行。 [benchmark_layernorm.py，58](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_layernorm.py#L58)

<a id="source-5066251f3f50a7"></a> `chunk_kda_bwd_dAv(q,k,v,do,A,scale,cu_seqlens,chunk_size,chunk_indices)`：该函数显式返回 (dA, dv)。 [chunk_bwd.py，322](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_bwd.py#L322)

<a id="source-b8c2efeb0da492"></a> `chunk_kda_bwd_wy_dqkg_fused(q,k,v,v_new,g,beta,A,h,do,dh,dv,scale,cu_seqlens,chunk_size,chunk_indices,transpose_state_layout)`：该函数显式返回 (dq, dk, dv, db, dg, dA)。 [chunk_bwd.py，374](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_bwd.py#L374)

<a id="source-d27d944879e311"></a> 入口 `chunk_kda_bwd(q,k,v,beta,Aqk,Akk,scale,initial_state,do,dht,g,g_org,cu_seqlens,chunk_indices,chunk_size,safe_gate,lower_bound,use_` 转调 cula_cuda.recompute_w_u_cuda。静态转调只能确定调用链，不证明一次指定输入实际运行。 [chunk_bwd.py，441](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_bwd.py#L441)

<a id="source-51ca2202abfe4b"></a> `chunk_kda_fwd(q,k,v,g,beta,scale,initial_state,output_final_state,cu_seqlens,cu_seqlens_cpu,chunk_indices,chunk_size,safe_gate,low`：该函数显式返回 (o, final_state, g, Aqk, Akk, w, u, qg, kg, v_new, h, initial_state)。 [chunk_fwd.py，39](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_fwd.py#L39)

<a id="source-a1947c61c59313"></a> 入口 `chunk_kda_fwd_intra(q,k,v,gk,beta,scale,cu_seqlens,chunk_size,chunk_indices,safe_gate,disable_recompute,use_tf32_inverse,unified_g` 转调 cula_cuda.chunk_kda_fwd_intra_cuda, cula_cuda.recompute_w_u_cuda。静态转调只能确定调用链，不证明一次指定输入实际运行。 [chunk_intra.py，307](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk_intra.py#L307)

<a id="source-98949fa76152a2"></a> 在本实现 `is_floating_point`。绑定 cuda::std::bool_constant（剩余模板参数见原行）。 [is_floating_point.rst，14](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/type_traits/is_floating_point.rst#L14)

<a id="source-a342f3250d06fd"></a> `create_mlp_cls(config,layer_idx,process_group,device,dtype)`：该函数显式返回 mlp_cls。 [gpt.py，123](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L123)

<a id="source-9e0d62eba56fc2"></a> `create_block(config,layer_idx,process_group,device,dtype)`：该函数显式返回 block。 [gpt.py，262](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L262)

<a id="source-1d5ebec7a01848"></a> `create_mixer_cls(config,layer_idx,process_group,device,dtype)`：该函数显式返回 mixer_cls。 [gpt.py，62](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L62)

<a id="source-af64eb0d77d38d"></a> 入口 `flash_mla_sparse_fwd(q,kv,indices,sm_scale,d_v,attn_sink,topk_length)` 转调 flash_mla_cuda.sparse_prefill_fwd。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，176](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L176)

<a id="source-9167e13d77f534"></a> 入口 `_flash_attn_varlen_forward(q,k,v,cu_seqlens_qo,cu_seqlens_kv,max_seqlen_qo,max_seqlen_kv,out,lse,causal,softmax_scale,is_varlen)` 转调 flash_mla_cuda.dense_prefill_fwd。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，214](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L214)

<a id="source-cc8d6fb0536c3c"></a> 入口 `_flash_attn_varlen_backward(do,q,k,v,out,lse,cu_seqlens_qo,cu_seqlens_kv,max_seqlen_qo,max_seqlen_kv,dq,dk,dv,causal,softmax_scale` 转调 flash_mla_cuda.dense_prefill_bwd。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，261](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L261)

<a id="source-82e68be5b09f9a"></a> 入口 `forward(ctx,q,k,v,cu_seqlens_qo,cu_seqlens_kv,max_seqlen_qo,max_seqlen_kv,causal,softmax_scale,is_varlen)` 转调 _flash_attn_varlen_forward。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，329](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L329)

<a id="source-393335dc389d76"></a> 入口 `flash_attn_varlen_func(q,k,v,cu_seqlens_qo,cu_seqlens_kv,max_seqlen_qo,max_seqlen_kv,dropout_p,softmax_scale,causal,deterministic,` 转调 FlashAttnVarlenFunc.apply。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，372](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L372)

<a id="source-3a7f40d9941faa"></a> 入口 `flash_attn_varlen_qkvpacked_func(qkv,cu_seqlens,max_seqlen,head_dim_qk,dropout_p,softmax_scale,causal,deterministic,is_varlen)` 转调 FlashAttnVarlenFunc.apply。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，395](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L395)

<a id="source-c8fa995276cee6"></a> 入口 `flash_attn_varlen_kvpacked_func(q,kv,cu_seqlens_qo,cu_seqlens_kv,max_seqlen_qo,max_seqlen_kv,head_dim_qk,dropout_p,softmax_scale,c` 转调 FlashAttnVarlenFunc.apply。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，415](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L415)

<a id="source-465e8908ba7452"></a> 入口 `flash_mla_with_kvcache(q,k_cache,block_table,cache_seqlens,head_dim_v,tile_scheduler_metadata,num_splits,softmax_scale,causal,is_f` 转调 flash_mla_cuda.sparse_decode_fwd, flash_mla_cuda.dense_decode_fwd。静态转调只能确定调用链，不证明一次指定输入实际运行。 [flash_mla_interface.py，53](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/flash_mla/flash_mla_interface.py#L53)

<a id="source-b35b4511a19a79"></a> 入口 `forward(self,q,k_shared,v_shared,unique_kv_cache,causal,use_fp16_qk_reduction,sm_scale,rope_scale,rope_theta)` 转调 self._batch_prefill_wrapper.forward_return_lse。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cascade.py，1006](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cascade.py#L1006)

<a id="source-ddcdcc35a97910"></a> `_alloc_symm_buffer_bytes(size_bytes,world_size,dtype,device,group_name)`：该函数显式返回 (ptrs, tensor, handle)。 [torch_symmetric_memory.py，45](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/torch_symmetric_memory.py#L45)

<a id="source-672309d30831c4"></a> `moe_prepare(experts_ids,scales,experts_statics,workspace,max_token_count_per_rank,ep_rank,ep_size,expert_count,slot_count,top_k)`：该函数显式返回 (prepared_local_expert_ids, prepared_local_scales, send_rank_count_cum_sum, gather_send_rank_indices, rec。 [trtllm_alltoall.py，189](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_alltoall.py#L189)

<a id="source-ab4d225a65c212"></a> `mnnvl_moe_alltoallv_prepare_without_allgather(expert_ids,scales,expert_statics,workspace,max_token_count_per_rank,ep_rank,ep_size,`：该函数显式返回 (alltoall_info, prepared_local_experts, prepared_local_scales, gathered_expert_statics)。 [trtllm_alltoall.py，486](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_alltoall.py#L486)

<a id="source-6b0cc50c86e7b4"></a> `mnnvl_moe_alltoallv_prepare(gathered_target_rank_ids,real_rank_token_count_cumsum,gathered_expert_ids,gathered_scales,max_token_co`：该函数显式返回 (alltoall_info, local_expert_ids, local_scales)。 [trtllm_alltoall.py，542](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_alltoall.py#L542)

<a id="source-4a7cf230ad35e8"></a> 入口 `gated_delta_rule_decode_pretranspose(q,k,v,state,A_log,a,dt_bias,b,scale,output,use_qk_l2norm,initial_state,initial_state_indices,` 转调 run_pretranspose_decode。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gdn_decode.py，118](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L118)

<a id="source-a2c673468c2c53"></a> 入口 `gated_delta_rule_decode(q,k,v,state,A_log,a,dt_bias,b,scale,output,use_qk_l2norm)` 转调 run_nontranspose_decode。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gdn_decode.py，466](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L466)

<a id="source-f63de250bd38f3"></a> 入口 `gated_delta_rule_mtp(q,k,v,initial_state,initial_state_indices,A_log,a,dt_bias,b,scale,output,intermediate_states_buffer,ssm_state` 转调 get_tile_v_mtp, run_mtp_decode。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gdn_decode.py，616](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L616)

<a id="source-6e15c28cffd915"></a> 入口 `gen_fp8_blockscale_gemm_sm90_module(use_fast_build)` 转调 is_cuda_version_at_least。静态转调只能确定调用链，不证明一次指定输入实际运行。 [fp8_blockscale.py，10](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/fp8_blockscale.py#L10)

<a id="source-119ae709eff4e5"></a> `get_checkpointing_ssu_uri(state_dtype,input_dtype,dt_dtype,weight_dtype,matrixA_dtype,stateIndex_dtype,state_scale_dtype,dim,dstat`：该函数显式返回 uri。 [checkpointing_ssu.py，75](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/mamba/checkpointing_ssu.py#L75)

<a id="source-fb75b281d06521"></a> `get_selective_state_update_uri(state_dtype,input_dtype,weight_dtype,matrixA_dtype,stateIndex_dtype,state_scale_dtype,dim,dstate,nt`：该函数显式返回 uri。 [selective_state_update.py，49](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/mamba/selective_state_update.py#L49)

<a id="source-b53641519c2018"></a> 入口 `recurrent_kda(q,k,v,g,beta,A_log,dt_bias,scale,initial_state,output_final_state,use_qk_l2norm_in_kernel,use_gate_in_kernel,lower_b` 转调 _run_recurrent_kda。静态转调只能确定调用链，不证明一次指定输入实际运行。 [kda_decode.py，41](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_decode.py#L41)

<a id="source-09995750940ea2"></a> `_silu_and_mul_scaled_nvfp4_experts_quantize_reference(a,mask,a_global_sf)`：该函数显式返回 (packed, sf)。 [activation.py，168](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/activation.py#L168)

<a id="source-4372db3f923938"></a> `_gdn_prefill_reference(q,k,v,state,A_log,a,dt_bias,b,cu_seqlens,scale)`：该函数显式返回 (output, new_state)。 [gdn.py，250](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gdn.py#L250)

<a id="source-92c75c5116b584"></a> `_gdn_decode_reference(q,k,v,state,A_log,a,dt_bias,b,scale)`：该函数显式返回 (output, new_state)。 [gdn.py，28](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gdn.py#L28)

<a id="source-805ddcd796156c"></a> `_gdn_mtp_reference(q,k,v,initial_state,initial_state_indices,A_log,a,dt_bias,b,scale,intermediate_states_buffer)`：该函数显式返回 (output, final_state)。 [gdn.py，507](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gdn.py#L507)

<a id="source-9f400a4b3f8998"></a> `_rmsnorm_fp4quant_reference(input,weight,y_fp4,block_scale,global_scale,eps,block_size)`：该函数显式返回 (packed, sf)。 [norm.py，659](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/norm.py#L659)

<a id="source-6f8f7ba4ac9a2c"></a> `scaled_fp8_quant_fake(input,scale,output)`：该函数显式返回 (output_tensor, scale_tensor)。 [act.py，144](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/act.py#L144)

<a id="source-b06505ab2d3d39"></a> 入口 `gemm_bf16xfp32(x,w_high,w_low,scale,use_fp32_output,use_splitk,split_flag)` 转调 torch.ops.hpc.gemm_bf16xfp32。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gemm.py，16](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/gemm.py#L16)

<a id="source-8a847053048ffc"></a> `rope_norm_store_kv_fp8_fake(key_cache,value_cache,qkv,cos_sin,num_seqlen_per_req,q_index,kvcache_indices,is_prefill,k_scale,v_scal`：该函数显式返回 (out_q_fp8, q_scale, split_k_flag)。 [rope.py，264](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/rope.py#L264)

<a id="source-50606d7e1b29bc"></a> 在本实现 `element_type`。绑定 long（剩余模板参数见原行）。 [read_write.h，20](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/read_write.h#L20)

<a id="source-82008de88ee4a0"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，370](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L370)

<a id="source-a3ffc1af607a64"></a> 在本实现 `ElementA`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，408](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L408)

<a id="source-8566e3dd7f85cb"></a> 在本实现 `ElementB`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，411](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L411)

<a id="source-b7533a52e2ddcc"></a> 在本实现 `ElementC`。绑定 cutlass::half_t（剩余模板参数见原行）。 [blackwell_functionality.md，453](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L453)

<a id="source-56ab30eecf4b36"></a> 在本实现 `ElementD`。绑定 cutlass::float_e2m1_t（剩余模板参数见原行）。 [blackwell_functionality.md，456](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L456)

<a id="source-43595183ae19de"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，460](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L460)

<a id="source-60d9c59b3c47e3"></a> 在本实现 `ElementCompute`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，462](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L462)

<a id="source-daf4b6cde043d9"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，479](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L479)

<a id="source-5af1e0d5bb4fab"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，479](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L479)

<a id="source-676a9cb83afb49"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，479](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L479)

<a id="source-a4bb5b66a876c6"></a> 在本实现 `ElementA`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，517](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L517)

<a id="source-42a55e609b3f6f"></a> 在本实现 `ElementA`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，517](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L517)

<a id="source-bd92e489895b0e"></a> 在本实现 `ElementA`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，517](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L517)

<a id="source-88d937ea3fadd2"></a> 在本实现 `ElementB`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，520](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L520)

<a id="source-613f097b132755"></a> 在本实现 `ElementB`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，520](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L520)

<a id="source-97cc699e8379c5"></a> 在本实现 `ElementB`。绑定 mx_float4_t（剩余模板参数见原行）。 [blackwell_functionality.md，520](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L520)

<a id="source-05d1a0d01dc679"></a> 在本实现 `ElementC`。绑定 cutlass::half_t（剩余模板参数见原行）。 [blackwell_functionality.md，562](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L562)

<a id="source-97e9307944c6c8"></a> 在本实现 `ElementC`。绑定 cutlass::half_t（剩余模板参数见原行）。 [blackwell_functionality.md，562](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L562)

<a id="source-37e26f06b715be"></a> 在本实现 `ElementC`。绑定 cutlass::half_t（剩余模板参数见原行）。 [blackwell_functionality.md，562](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L562)

<a id="source-c7b39f6f98de04"></a> 在本实现 `ElementD`。绑定 cutlass::float_e2m1_t（剩余模板参数见原行）。 [blackwell_functionality.md，565](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L565)

<a id="source-b5b352c1171d51"></a> 在本实现 `ElementD`。绑定 cutlass::float_e2m1_t（剩余模板参数见原行）。 [blackwell_functionality.md，565](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L565)

<a id="source-ccc3cf94d401af"></a> 在本实现 `ElementD`。绑定 cutlass::float_e2m1_t（剩余模板参数见原行）。 [blackwell_functionality.md，565](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L565)

<a id="source-6783b333a83aef"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，569](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L569)

<a id="source-8c27afc4419f5f"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，569](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L569)

<a id="source-d6340d8595308a"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，569](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L569)

<a id="source-8bbb08b65e9314"></a> 在本实现 `ElementCompute`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，571](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L571)

<a id="source-d924af62369784"></a> 在本实现 `ElementCompute`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，571](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L571)

<a id="source-4fa1ddce577522"></a> 在本实现 `ElementCompute`。绑定 float（剩余模板参数见原行）。 [blackwell_functionality.md，571](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L571)

<a id="source-a0f02589a2128c"></a> 在本实现 `ElementA`。绑定 cutlass::half_t（剩余模板参数见原行）。 [quickstart.md，355](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L355)

<a id="source-16b89ef0c47d8d"></a> 在本实现 `ElementA`。绑定 cutlass::half_t（剩余模板参数见原行）。 [quickstart.md，355](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L355)

<a id="source-8d746f980f4439"></a> 在本实现 `ElementB`。绑定 cutlass::half_t（剩余模板参数见原行）。 [quickstart.md，360](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L360)

<a id="source-e32a7b1fe58276"></a> 在本实现 `ElementB`。绑定 cutlass::half_t（剩余模板参数见原行）。 [quickstart.md，360](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L360)

<a id="source-e344d9007e9972"></a> 在本实现 `ElementC`。绑定 cutlass::half_t（剩余模板参数见原行）。 [quickstart.md，365](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L365)

<a id="source-315417ee2ddc1f"></a> 在本实现 `ElementC`。绑定 cutlass::half_t（剩余模板参数见原行）。 [quickstart.md，365](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L365)

<a id="source-e700ff61a03f49"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [quickstart.md，369](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L369)

<a id="source-2145e37bc2a335"></a> 在本实现 `ElementAccumulator`。绑定 float（剩余模板参数见原行）。 [quickstart.md，369](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L369)

<a id="source-79fa79c79fa960"></a> 在本实现 `ElementA`。绑定 cutlass::float_e4m3_t（剩余模板参数见原行）。 [quickstart.md，671](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L671)

<a id="source-57aea2d7398761"></a> 在本实现 `ElementA`。绑定 cutlass::float_e4m3_t（剩余模板参数见原行）。 [quickstart.md，671](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L671)

<a id="source-de05d2f9f48a70"></a> 在本实现 `ElementB`。绑定 cutlass::float_e4m3_t（剩余模板参数见原行）。 [quickstart.md，672](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L672)

<a id="source-c673a6fd751fd7"></a> 在本实现 `ElementB`。绑定 cutlass::float_e4m3_t（剩余模板参数见原行）。 [quickstart.md，672](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L672)

<a id="source-5bce85223dad45"></a> 在本实现 `ElementC`。绑定 cutlass::float_e4m3_t（剩余模板参数见原行）。 [quickstart.md，673](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L673)

<a id="source-6d5aa08c25829a"></a> 在本实现 `ElementC`。绑定 cutlass::float_e4m3_t（剩余模板参数见原行）。 [quickstart.md，673](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L673)

<a id="source-d7a7da096a9c65"></a> 在本实现 `ElementD`。绑定 cutlass::float_e4m3_t（剩余模板参数见原行）。 [quickstart.md，674](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L674)

[返回接口的参数、形状和实际转调（1）专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
