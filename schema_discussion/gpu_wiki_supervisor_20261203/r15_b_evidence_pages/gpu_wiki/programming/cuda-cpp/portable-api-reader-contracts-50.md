# PORTABLE · 读具名调用的输入（50）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-b6194cd33c7e49"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。实际传入 `buffer.device`。 [adapter.py 第 109 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/adapter.py#L109)

<a id="read-c6f63fc3086b51"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_xqa_reference_correctness.py 第 82 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_xqa_reference_correctness.py#L82)

<a id="read-62fb3adaff719d"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [hgemv.py 第 53 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.py#L53)

<a id="read-7baa5822ec7b7a"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [hgemv.py 第 62 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.py#L62)

<a id="read-bae9b85c574422"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_sampling_from_logits_reference_correctness.py 第 31 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_sampling_from_logits_reference_correctness.py#L31)

<a id="read-ce660d5d26c36e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_dcp_alltoall.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L132)

<a id="read-407a1d888ee844"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_dcp_alltoall.py 第 145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L145)

<a id="read-de5f5d77a5fc25"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_dcp_alltoall.py 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L151)

<a id="read-9005edb90646e6"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_dcp_alltoall.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L162)

<a id="read-ec2030416e000e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_dcp_alltoall.py 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L192)

<a id="read-38afdd304970c9"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_dcp_alltoall.py 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L198)

<a id="read-97e257f25c27d3"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_dcp_alltoall.py 第 208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L208)

<a id="read-3dedc7c58c186f"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [trtllm_mnnvl_ar.py 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L183)

<a id="read-0d3ba4615f6219"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_apply_rope_reference_correctness.py 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_reference_correctness.py#L36)

<a id="read-2a75739f6992df"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_single_decode_reference_correctness.py 第 39 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_single_decode_reference_correctness.py#L39)

<a id="read-e2a872767a8c22"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [profile_driver.py 第 202 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/profile_driver.py#L202)

<a id="read-88dcb816a62911"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_unified_moe_fuzz.py 第 591 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L591)

<a id="read-5dec327744afbd"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_unified_moe_fuzz.py 第 634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L634)

<a id="read-5181a28f76f214"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_unified_moe_fuzz.py 第 676 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L676)

<a id="read-a13436451589e5"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_unified_moe_fuzz.py 第 684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L684)

<a id="read-a352fd6d7b0322"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_unified_moe_fuzz.py 第 779 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L779)

<a id="read-d4d4037029abfb"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_apply_rope_pos_ids_inplace_reference_correctness.py 第 42 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_pos_ids_inplace_reference_correctness.py#L42)

<a id="read-3bf4c2e13bcb5e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [benchmark.py 第 261 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/benchmark.py#L261)

<a id="read-9212c0d29ce361"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [benchmark.py 第 263 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/benchmark.py#L263)

<a id="read-cd310b7812334b"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [conv2d_test_utils.py 第 315 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_test_utils.py#L315)

<a id="read-e07d22bf7052bc"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [_runner_bwd.py 第 312 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L312)

<a id="read-0fa9653c673af7"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [_runner_bwd.py 第 318 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L318)

<a id="read-20217d8e8736e2"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [_runner_bwd.py 第 343 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L343)

<a id="read-0fc2afe9d8f631"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [_runner_bwd.py 第 345 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L345)

<a id="read-d01206d6b910cf"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [_runner_bwd.py 第 355 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L355)

<a id="read-e68fb106ab4790"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [_runner_bwd.py 第 359 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L359)

<a id="read-edbd6fbe78161c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_apply_rope_inplace_reference_correctness.py 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_inplace_reference_correctness.py#L36)

<a id="read-2adaf94c39d20f"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_batch_attention_run_reference_correctness.py 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_batch_attention_run_reference_correctness.py#L68)

<a id="read-27d9df80737b3e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_trtllm_gen_moe_autotune_tactics.py 第 420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L420)

<a id="read-dce68a4d515b27"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_trtllm_gen_moe_autotune_tactics.py 第 765 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L765)

<a id="read-602fefe405d871"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_cutlass_fused_moe_reference_correctness.py 第 74 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_cutlass_fused_moe_reference_correctness.py#L74)

<a id="read-dd2d9ce8b8b960"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 261 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L261)

<a id="read-e5c7b3ba73e206"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 269 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L269)

<a id="read-ed11826b678e66"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 291 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L291)

<a id="read-dc9d2ac6fa120d"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 302 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L302)

<a id="read-053228aab1825e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 309 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L309)

<a id="read-fdddd369c1189e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 320 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L320)

<a id="read-8cc71ff5ab64b1"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 430 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L430)

<a id="read-858e4f6d79d7d2"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_baichuan.py 第 439 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L439)

<a id="read-d1fa1b0b0e4a2c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [prof.py 第 44 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/bench/prof.py#L44)

<a id="read-40d94dfa0f26a1"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [prof.py 第 53 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/bench/prof.py#L53)

<a id="read-3bd7dc79e3499b"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_pod_with_paged_kv_cache_run_reference_correctness.py 第 88 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_pod_with_paged_kv_cache_run_reference_correctness.py#L88)

<a id="read-caa02e6fc8caab"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_rmsnorm_quant_reference_correctness.py 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_rmsnorm_quant_reference_correctness.py#L35)

<a id="read-7fb4add40737a0"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_gemma_ar_fusion.py 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gemma_ar_fusion.py#L156)

<a id="read-68b5024068b5d9"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_xqa_batch_decode_reference_correctness.py 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_xqa_batch_decode_reference_correctness.py#L90)

<a id="read-908c57e5cf0c2c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [elu.py 第 41 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.py#L41)

<a id="read-747291af712c79"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [elu.py 第 46 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.py#L46)

<a id="read-77ee23074c3d7e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_top_k_mask_logits_reference_correctness.py 第 26 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_k_mask_logits_reference_correctness.py#L26)

<a id="read-db5817c3efabcb"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_flash_mla_sparse_decoding.py 第 162 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_flash_mla_sparse_decoding.py#L162)

<a id="read-bbfadb9e9b1f5c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_flash_mla_sparse_decoding.py 第 164 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_flash_mla_sparse_decoding.py#L164)

<a id="read-f0c93281e714ab"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_flash_mla_sparse_decoding.py 第 224 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_flash_mla_sparse_decoding.py#L224)

<a id="read-866fb46735bb2f"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [nms.py 第 51 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.py#L51)

<a id="read-89dc5ac3d9e70c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [nms.py 第 57 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.py#L57)

<a id="read-da50e2208cd1e3"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_nvfp4_quantize_reference_correctness.py 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_nvfp4_quantize_reference_correctness.py#L41)

<a id="read-05bbdc78d893c6"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_sliding_window.py 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sliding_window.py#L90)

<a id="read-c6e78ee53d7d8e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_sliding_window.py 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sliding_window.py#L164)

<a id="read-6da615c52336c7"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_sliding_window.py 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_sliding_window.py#L167)

<a id="read-935e4eca4321cd"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_rope_quantize_fp8_reference_correctness.py 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_rope_quantize_fp8_reference_correctness.py#L76)

<a id="read-590eaa626b1478"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [softmax.py 第 45 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.py#L45)

<a id="read-f1dab8a70b0f87"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [softmax.py 第 54 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.py#L54)

<a id="read-4f533e90cffa57"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_layernorm_reference_correctness.py 第 30 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_layernorm_reference_correctness.py#L30)

<a id="read-d83b99597028e4"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_chain_speculative_sampling_reference_correctness.py 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_chain_speculative_sampling_reference_correctness.py#L63)

<a id="read-fb615dc1b1ecaf"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_mla_rope_quantize_fp8_reference_correctness.py 第 71 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mla_rope_quantize_fp8_reference_correctness.py#L71)

<a id="read-17776a537c11f9"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_fuse_moe_blockwise.py 第 348 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L348)

<a id="read-cd4bf19e8dd556"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_mhc_pre_big_fuse.py 第 229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mhc_pre_big_fuse.py#L229)

<a id="read-19d35cafd9ae1c"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_mhc_pre_big_fuse.py 第 232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mhc_pre_big_fuse.py#L232)

<a id="read-03dc338b39fac8"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [bench_mhc_pre_big_fuse.py 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mhc_pre_big_fuse.py#L237)

<a id="read-6dff7d46a4dca1"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_block_sparse_run_reference_correctness.py 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_block_sparse_run_reference_correctness.py#L64)

<a id="read-b4ea77558b8f69"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_merge_state_in_place_reference_correctness.py 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_merge_state_in_place_reference_correctness.py#L41)

<a id="read-ee8536682915aa"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [conv2d_test_utils.py 第 315 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_test_utils.py#L315)

<a id="read-d16179c6da92fa"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_mm_bf16_reference_correctness.py 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mm_bf16_reference_correctness.py#L41)

<a id="read-27472ffb48b22b"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_silu_and_mul_reference_correctness.py 第 30 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_silu_and_mul_reference_correctness.py#L30)

<a id="read-34fbb02fe30233"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_fuse_allreduce_rmsnorm_high_throughput.py 第 70 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_high_throughput.py#L70)

<a id="read-4417155290b95b"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_fuse_allreduce_rmsnorm_high_throughput.py 第 91 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_high_throughput.py#L91)

<a id="read-09b739a0aebe33"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_var_block_sparse_run_reference_correctness.py 第 82 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_var_block_sparse_run_reference_correctness.py#L82)

<a id="read-7f338bf0f1eabc"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gptj.py 第 118 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L118)

<a id="read-12ef0d54cf78b4"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gptj.py 第 123 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L123)

<a id="read-0564594c1af505"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gptj.py 第 137 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L137)

<a id="read-4a480e74f96ef9"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gptj.py 第 148 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L148)

<a id="read-05ad16bcc91aa1"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gptj.py 第 155 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L155)

<a id="read-4eb5a26cc2ea28"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [test_gptj.py 第 166 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L166)

<a id="read-46ce7bcfe74609"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [compute_utilization.py 第 490 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/common/compute_utilization.py#L490)

<a id="read-81e63815552114"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [mixed_comm.py 第 597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L597)

<a id="read-824824efd2fe8e"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [mixed_comm.py 第 930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L930)

<a id="read-bd7e187b1b6a7a"></a> `torch.cuda.synchronize`。等待指定设备所有流上此前提交的工作完成。本调用没有显式数据实参。 [trtllm_moe_alltoall.py 第 759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_moe_alltoall.py#L759)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
