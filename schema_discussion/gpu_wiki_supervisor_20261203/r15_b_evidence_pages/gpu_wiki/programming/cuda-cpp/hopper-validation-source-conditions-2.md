# HOPPER · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1199d5f91b23a"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L381)

<a id="rule-72c292a1618d2"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L355)

<a id="rule-97a7a3feecf94"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L368)

<a id="rule-49c6fbee7e92e"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L381)

<a id="rule-7719334e87885"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load.cu#L394)

<a id="rule-89b7b217dba99"></a> `SM90_CuTe_Hopper / Tma_Load_Coalesce`。测试要求 `rank(tma.get_tma_tensor(shape(gmem_layout))(0))` 等于 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load.cu#L394)

<a id="rule-26efff5bff457"></a> `benchmark_attn`。分支 `page_size is not None`。断言要求 `seqlen % page_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L303)

<a id="rule-42e6f419243bc"></a> 测试要求 `int(h_in[k])` 等于 `int(h_out[k])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_load.cu#L145)

<a id="rule-e320cbc0303b1"></a> 测试要求 `int(h_in[k])` 等于 `int(h_out[k])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_load.cu#L145)

<a id="rule-1325a1f202a5c"></a> 测试要求 `int(h_in[k])` 等于 `int(h_out[k])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/bulk_store.cu#L127)

<a id="rule-f2bf616b67afc"></a> 测试要求 `int(h_in[k])` 等于 `int(h_out[k])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/bulk_store.cu#L127)

<a id="rule-7603e6c66e89f"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load_testbed.hpp#L206)

<a id="rule-525a88cc16ebf"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L206)

<a id="rule-e52583d4fc48c"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/tma_load_testbed.hpp#L206)

<a id="rule-32f3b0c070dab"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L231)

<a id="rule-1ff7415d4c8e1"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L231)

<a id="rule-d3e40d93d1b31"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store_testbed.hpp#L192)

<a id="rule-99c2d3ee0cabb"></a> 测试要求 `hA_in(i)` 等于 `hA_out(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L192)

<a id="rule-9aeb3a5e650b2"></a> `HopperChunkKDAFunction.forward`。断言要求 `num_qk_heads` 大于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L59)

<a id="rule-d020a0ca37f4b"></a> `HopperChunkKDAFunction.forward`。断言要求 `num_v_heads % num_qk_heads` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L61)

<a id="rule-ec62f7ccd0d6f"></a> `HopperChunkKDAFunction.forward`。断言要求 `num_v_heads` 大于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L60)

<a id="rule-d9abef1336c0c"></a> `HopperChunkKDAFunction.forward`。断言要求 `q.shape[:2]` 等于 `v.shape[:2]` 等于 `g.shape[:2]`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L55)

<a id="rule-0a6bba30486ae"></a> `HopperChunkKDAFunction.forward`。断言要求 `q.shape` 等于 `k.shape`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L54)

<a id="rule-1c5579822aa81"></a> `HopperChunkKDAFunction.forward`。分支 `use_gate_in_kernel；safe_gate`。断言要求 `lower_bound` 对象不同于 `None`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L75)

<a id="rule-a891336514c52"></a> `_write_ninja_file`。断言要求 `len(sources)` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/setup.py#L180)

<a id="rule-bcac81f008e12"></a> `_write_ninja_file`。断言要求 `len(sources)` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/hopper/setup.py#L167)

<a id="rule-f8a8a2f057ef4"></a> `_write_ninja_file`。断言要求 `len(sources)` 等于 `len(objects)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/setup.py#L179)

<a id="rule-837729fb68d28"></a> `_write_ninja_file`。断言要求 `len(sources)` 等于 `len(objects)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/hopper/setup.py#L166)

<a id="rule-fb7184f146c0f"></a> `cudnn_spda_bwd_setup`。断言要求 `cudnn` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L153)

<a id="rule-adee9b98b80db"></a> `cudnn_spda_bwd_setup`。断言要求 `g.shape` 等于 `(b, nheads, seqlen_q, headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L150)

<a id="rule-a1f174c48feb2"></a> `cudnn_spda_bwd_setup`。断言要求 `lse.shape` 等于 `(b, nheads, seqlen_q, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L152)

<a id="rule-3740a6f420c06"></a> `cudnn_spda_bwd_setup`。断言要求 `o.shape` 等于 `(b, nheads, seqlen_q, headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L151)

<a id="rule-7b829c2a86050"></a> `cudnn_spda_bwd_setup`。断言要求 `v.shape` 等于 `(b, nheads_k, seqlen_k, headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L149)

<a id="rule-838b399f3396f"></a> `cudnn_spda_setup`。断言要求 `cudnn` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L95)

<a id="rule-a03cb519275d2"></a> `cudnn_spda_setup`。断言要求 `v.shape` 等于 `(b, nheads_k, seqlen_k, headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L94)

<a id="rule-a1c24784e91b4"></a> `cula_kda_prefill`。断言要求 `beta.shape` 等于 `(batch_size, seq_len, num_v_heads)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L248)

<a id="rule-71e20cbf52a96"></a> `cula_kda_prefill`。断言要求 `g.shape` 等于 `(batch_size, seq_len, num_v_heads, head_dim)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L242)

<a id="rule-e76924db13145"></a> `cula_kda_prefill`。断言要求 `num_qk_heads` 大于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L237)

<a id="rule-4d5aa0b03b1ba"></a> `cula_kda_prefill`。断言要求 `num_v_heads % num_qk_heads` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L239)

<a id="rule-20498b80aef6d"></a> `cula_kda_prefill`。断言要求 `num_v_heads` 大于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L238)

<a id="rule-0659907574729"></a> `cula_kda_prefill`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L257)

<a id="rule-63b359cdb111c"></a> `cula_kda_prefill`。断言要求 `q.shape[-1]` 等于 `k.shape[-1]` 等于 `v.shape[-1]` 等于 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L259)

<a id="rule-8fab1b79de766"></a> `cula_kda_prefill`。断言要求 `q.shape[:2]` 等于 `v.shape[:2]` 等于 `g.shape[:2]`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L232)

<a id="rule-351ccaefa9b35"></a> `cula_kda_prefill`。断言要求 `q.shape` 等于 `k.shape`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L231)

<a id="rule-7e31bf7e6c23c"></a> `cula_kda_prefill`。断言要求 `safe_gate`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L206)

<a id="rule-661ab65b34005"></a> `cula_kda_prefill`。断言要求 `v.shape` 等于 `(batch_size, seq_len, num_v_heads, head_dim)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L245)

<a id="rule-422c79b883092"></a> `cula_kda_prefill`。断言要求 （`beta.dtype` 等于 `torch.bfloat16`） 或 （`beta.dtype` 等于 `torch.float32`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L258)

<a id="rule-0e2fc00551a86"></a> `cula_kda_prefill`。分支 `initial_state is not None`。断言要求 `initial_state.dtype` 等于 `torch.float32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L219)

<a id="rule-048dc9e9545a3"></a> `cula_kda_prefill`。分支 `initial_state is not None`。断言要求 `initial_state.shape` 等于 `(expected_num_states, num_v_heads, head_dim, head_dim)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L253)

<a id="rule-0dd88201d30ea"></a> `cula_kda_prefill`。分支 `use_gate_in_kernel`。断言要求 `'A_log'` 属于 `kwargs`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L223)

<a id="rule-1660a1c612644"></a> `main`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_split_kv.py#L36)

<a id="rule-6bc9e942e3dec"></a> `test_batch_decode_paged`。测试把 `'batch_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L671)

<a id="rule-1c18949c7a918"></a> `test_batch_decode_paged`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L674)

<a id="rule-fd8c552dd6ff7"></a> `test_batch_decode_paged`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L673)

<a id="rule-d8c3e8a8b5f10"></a> `test_batch_decode_paged`。测试把 `'num_qo_heads,num_kv_heads'` 轮换为 `[(32, 8), (16, 4), (8, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L672)

<a id="rule-b3c9fcb68f730"></a> `test_batch_paged_prefill`。测试把 `'batch_size'` 轮换为 `[1, 4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L208)

<a id="rule-0c496a99fb610"></a> `test_batch_paged_prefill`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L213)

<a id="rule-8c25df7ae2f75"></a> `test_batch_paged_prefill`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L214)

<a id="rule-14412144098c3"></a> `test_batch_paged_prefill`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L215)

<a id="rule-070140825bd96"></a> `test_batch_paged_prefill`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L212)

<a id="rule-ffbda29adfccf"></a> `test_batch_paged_prefill`。测试把 `'num_qo_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L211)

<a id="rule-657df46c08c71"></a> `test_batch_paged_prefill`。测试把 `'page_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L210)

<a id="rule-6154a0d4c92b4"></a> `test_batch_paged_prefill`。测试把 `'seq_len'` 轮换为 `[11, 12, 99, 1763, 9999, 32767]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L209)

<a id="rule-2825d28726d74"></a> `test_batch_prefill_paged`。测试把 `'batch_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L394)

<a id="rule-2889958f12a4a"></a> `test_batch_prefill_paged`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L397)

<a id="rule-649cafb10b333"></a> `test_batch_prefill_paged`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L398)

<a id="rule-09dd8d5f7368f"></a> `test_batch_prefill_paged`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L396)

<a id="rule-335829cdb55d2"></a> `test_batch_prefill_paged`。测试把 `'num_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L395)

<a id="rule-635625c79491b"></a> `test_batch_prefill_paged_gqa`。测试把 `'batch_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L529)

<a id="rule-33e825f1f9e10"></a> `test_batch_prefill_paged_gqa`。测试把 `'causal'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L532)

<a id="rule-00b3ba664d196"></a> `test_batch_prefill_paged_gqa`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L533)

<a id="rule-e4f152753607b"></a> `test_batch_prefill_paged_gqa`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L531)

<a id="rule-dffa5c6fb4f2b"></a> `test_batch_prefill_paged_gqa`。测试把 `'num_qo_heads,num_kv_heads'` 轮换为 `[(32, 8), (16, 4), (8, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L530)

<a id="rule-1c9db9867134c"></a> `test_batch_prefill_paged_scale_types`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L790)

<a id="rule-4366f45245b54"></a> `test_batch_prefill_paged_scale_types`。测试把 `'scale_type'` 轮换为 `['per_head', 'per_tensor']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L789)

<a id="rule-6d732a7d55655"></a> `test_batch_prefill_ragged`。测试把 `'batch_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L251)

<a id="rule-ac918c251bde6"></a> `test_batch_prefill_ragged`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L254)

<a id="rule-c29e920b2c4e5"></a> `test_batch_prefill_ragged`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L255)

<a id="rule-57b49b068d6ad"></a> `test_batch_prefill_ragged`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L253)

<a id="rule-be8e3f0e320c7"></a> `test_batch_prefill_ragged`。测试把 `'num_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L252)

<a id="rule-62516b32332fa"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'batch_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L305)

<a id="rule-59052ebb5766f"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'causal'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L317)

<a id="rule-407f12e7c1d66"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L316)

<a id="rule-d67d73634bc28"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L318)

<a id="rule-d4e28ebca2cd9"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'kv_len, qo_len, prefix_len_ptr, token_pos_in_items_ptr, token_pos_in_items_len, max_item_len_ptr'` 轮换为 `[(54, 37, 17, list(range(17)) + list(range(19)) + [0], 100, [18]), (97, 81, 16, list(range(80)) + [0], 97, [79])]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L306)

<a id="rule-8a2b06023a003"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L319)

<a id="rule-55f15b455941d"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L314)

<a id="rule-eac697e6aaf8c"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L315)

<a id="rule-627ee43cc7f30"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'page_size'` 轮换为 `[1, 5, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L313)

<a id="rule-b6454bfdf617a"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3`。测试把 `'return_lse'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L320)

<a id="rule-81fa5cd8a7043"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'batch_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L415)

<a id="rule-e6ad496726103"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'causal'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L447)

<a id="rule-33e88aca8f2d0"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L446)

<a id="rule-5e04ad2ca6893"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L448)

<a id="rule-db548d7203b0b"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L449)

<a id="rule-ef2750f4cae49"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L444)

<a id="rule-552496a230d6d"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L445)

<a id="rule-af223d7b43557"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'page_size'` 轮换为 `[1, 5, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L443)

<a id="rule-a9b8951db14f6"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring_fa3_bsz2`。测试把 `'return_lse'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L450)

<a id="rule-7ba2982801e29"></a> `test_batch_ragged_prefill`。测试把 `'batch_size'` 轮换为 `[1, 4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L59)

[返回HOPPER 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-c81fd6164)
