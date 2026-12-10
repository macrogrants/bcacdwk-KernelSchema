# B200 · FlashInfer 0.6.2 作者 benchmark 的实测与未出数条件

原作者的 B200 stdout 把一次命令的多个 backend 连续打印。每行将其毫秒转换为微秒；过滤例外时先查同一运行是否打开允许误差的选项，只有 PERF 输出的后端才有时间。此处计量不提供 NCU counter 或 B300 兼容保证。

<a id="run-3"></a> **`BatchPrefillWithPagedKVCacheWrapper`**，batch_size=1, num_qo_heads=64, num_kv_heads=8, head_dim_qk=128, s_qo=1024, s_kv=1024, page_size=16, causal=True, q_dtype=torch.bfloat16, kv_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=True。`fa2` 中位 11.616 µs，标准差 7.3076 µs；`cudnn` 中位 20.448 µs，标准差 0.7821 µs；`trtllm-gen` 中位 10.416 µs，标准差 0.126 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L3-L27)

<a id="run-29"></a> **`BatchPrefillWithRaggedKVCacheWrapper`**，batch_size=16, num_qo_heads=128, num_kv_heads=128, head_dim_qk=192, s_qo=1024, s_kv=1024, page_size=0, causal=True, q_dtype=torch.bfloat16, kv_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=True。`fa2` 中位 507.7125 µs，标准差 3.491 µs；`cutlass` 中位 515.7455 µs，标准差 3.9362 µs；`cudnn` 中位 291.505 µs，标准差 1.4704 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L29-L49)

<a id="run-52"></a> **`BatchDecodeWithPagedKVCacheWrapper`**，batch_size=16, num_qo_heads=64, num_kv_heads=8, head_dim_qk=128, s_qo=1, s_kv=1024, page_size=16, causal=False, q_dtype=torch.bfloat16, kv_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=True。`fa2` 中位 50.48 µs，标准差 0.3465 µs；`fa2_tc` 中位 21.8245 µs，标准差 0.2648 µs；`cudnn` 中位 15.152 µs，标准差 0.3298 µs；`trtllm-gen` 中位 13.504 µs，标准差 0.2337 µs；`trtllm-native` 中位 13.488 µs，标准差 0.2648 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L52-L73)

<a id="run-76"></a> **`BatchMLAPagedAttentionWrapper`**，batch_size=16, num_qo_heads=128, num_kv_heads=128, s_qo=1, s_kv=1024, page_size=32, causal=False, q_dtype=torch.bfloat16, kv_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`trtllm-native` 中位 24.3205 µs，标准差 1.5404 µs；`fa2` 中位 39.1525 µs，标准差 0.2523 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L76-L100)

<a id="run-102"></a> **`bmm_fp8`**，batch_size=64, m=4, n=1024, k=7168, input_dtype=torch.float8_e4m3fn, refcheck=True, allow_output_mismatch=False。`cudnn` 中位 84.528 µs，标准差 0.4424 µs；`cublas` 中位 84.641 µs，标准差 0.4454 µs；`cutlass` 中位 86.2085 µs，标准差 0.4249 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L102-L116)

<a id="run-118"></a> **`gemm_fp8_nt_groupwise`**，batch_size=1, m=16, n=1024, k=7168, input_dtype=fp8_e4m3, refcheck=True, allow_output_mismatch=False。`cutlass` 中位 16.048 µs，标准差 0.1182 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L118-L128)

<a id="run-130"></a> **`group_gemm_fp8_nt_groupwise`**，batch_size=1, m=16, n=1024, k=7168, input_dtype=fp8_e4m3, refcheck=True, allow_output_mismatch=False。`cutlass` 中位 22.8325 µs，标准差 0.1976 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L130-L141)

<a id="run-143"></a> **`mm_fp4`**，batch_size=1, m=512, n=1024, k=7168, input_dtype=fp8_e4m3, refcheck=True, allow_output_mismatch=False。`cudnn` 中位 9.152 µs，标准差 0.1105 µs；`cutlass` 中位 10.176 µs，标准差 0.0976 µs；`trtllm` 中位 11.84 µs，标准差 0.1771 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L143-L153)

<a id="run-155"></a> **`mm_fp4`**，batch_size=1, m=512, n=1024, k=7168, input_dtype=fp8_e4m3, refcheck=True, allow_output_mismatch=False。`cudnn_autotune` 中位 9.1355 µs，标准差 0.1434 µs；`cutlass_autotune` 中位 9.936 µs，标准差 0.1464 µs；`trtllm_autotune` 中位 14.048 µs，标准差 0.1629 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L155-L174)

<a id="run-176"></a> **`trtllm_fp4_block_scale_moe`**，input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`trtllm` 中位 131.376 µs，标准差 0.7721 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L176-L186)

<a id="run-188"></a> **`trtllm_fp4_block_scale_moe`**，input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`trtllm` 中位 96.896 µs，标准差 0.8233 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L188-L198)

<a id="run-200"></a> **`trtllm_fp8_block_scale_moe`**，input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`trtllm` 中位 303.0245 µs，标准差 1.7412 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L200-L210)

<a id="run-212"></a> **`trtllm_fp8_per_tensor_scale_moe`**，input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`trtllm` 中位 92.0 µs，标准差 0.3812 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L212-L222)

<a id="run-224"></a> 运行第 224 行开始，未打印 PERF。有 2 个错误行，首个在 233。 [运行头](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L224)

<a id="run-236"></a> **`cutlass_fused_moe`**，input_dtype=torch.float16, refcheck=False, allow_output_mismatch=False。`cutlass` 中位 27.808 µs，标准差 0.2717 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L236-L244)

<a id="run-246"></a> **`cutlass_fused_moe`**，input_dtype=torch.float16, refcheck=False, allow_output_mismatch=False。`cutlass` 中位 28.432 µs，标准差 0.1927 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L246-L254)

<a id="run-256"></a> **`cutlass_fused_moe`**，input_dtype=torch.float16, refcheck=False, allow_output_mismatch=False。`cutlass` 中位 29.984 µs，标准差 0.3417 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L256-L264)

<a id="run-266"></a> **`cutlass_fused_moe`**，input_dtype=torch.float16, refcheck=False, allow_output_mismatch=False。`cutlass` 中位 28.32 µs，标准差 0.3103 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L266-L274)

<a id="run-276"></a> **`cutlass_fused_moe`**，input_dtype=torch.float16, refcheck=False, allow_output_mismatch=False。`cutlass` 中位 26.368 µs，标准差 0.2926 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L276-L284)

<a id="run-286"></a> **`rmsnorm`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 2.912 µs，标准差 0.0781 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L286-L293)

<a id="run-295"></a> **`rmsnorm`**，batch_size=64, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 3.424 µs，标准差 0.0837 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L295-L302)

<a id="run-304"></a> **`rmsnorm`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 2.56 µs，标准差 0.0779 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L304-L311)

<a id="run-313"></a> **`rmsnorm`**，batch_size=16, input_dtype=torch.float16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 2.56 µs，标准差 0.0852 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L313-L320)

<a id="run-322"></a> **`rmsnorm`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 2.912 µs，标准差 0.1132 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L322-L329)

<a id="run-331"></a> **`rmsnorm_quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 2.944 µs，标准差 0.0504 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L331-L340)

<a id="run-342"></a> **`rmsnorm_quant`**，batch_size=64, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 3.4715 µs，标准差 0.0893 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L342-L351)

<a id="run-353"></a> **`rmsnorm_quant`**，batch_size=32, input_dtype=torch.float16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 2.912 µs，标准差 0.1014 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L353-L362)

<a id="run-364"></a> **`fused_add_rmsnorm_quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 3.232 µs，标准差 0.1025 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L364-L374)

<a id="run-376"></a> **`fused_add_rmsnorm_quant`**，batch_size=64, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 3.936 µs，标准差 0.0618 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L376-L386)

<a id="run-388"></a> **`fused_add_rmsnorm_quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 3.2 µs，标准差 0.0837 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L388-L398)

<a id="run-400"></a> **`rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 6.0165 µs，标准差 0.1538 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L400-L411)

<a id="run-413"></a> **`rmsnorm_fp4quant`**，batch_size=64, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 6.656 µs，标准差 0.1058 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L413-L424)

<a id="run-426"></a> **`rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 4.512 µs，标准差 0.1259 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L426-L437)

<a id="run-439"></a> **`rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 6.3035 µs，标准差 0.1168 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L439-L450)

<a id="run-452"></a> **`rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.344 µs，标准差 0.2177 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L452-L463)

<a id="run-465"></a> **`rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 4.032 µs，标准差 0.1296 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L465-L476)

<a id="run-478"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.248 µs，标准差 0.1057 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L478-L491)

<a id="run-493"></a> **`add_rmsnorm_fp4quant`**，batch_size=64, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.792 µs，标准差 0.1057 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L493-L506)

<a id="run-508"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 3.616 µs，标准差 0.0886 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L508-L521)

<a id="run-523"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.536 µs，标准差 0.1094 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L523-L536)

<a id="run-538"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.344 µs，标准差 0.1559 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L538-L551)

<a id="run-553"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 3.968 µs，标准差 0.1344 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L553-L566)

<a id="run-568"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.248 µs，标准差 0.1353 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L568-L581)

<a id="run-583"></a> **`add_rmsnorm_fp4quant`**，batch_size=64, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.632 µs，标准差 0.1382 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L583-L596)

<a id="run-598"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 3.7915 µs，标准差 0.0935 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L598-L611)

<a id="run-613"></a> **`add_rmsnorm_fp4quant`**，batch_size=32, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cute-dsl` 中位 5.376 µs，标准差 0.0978 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L613-L626)

<a id="run-628"></a> **`mxfp8_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 6.784 µs，标准差 0.0718 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L628-L637)

<a id="run-639"></a> **`mxfp8_quantize`**，m=2048, k=8192, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 14.832 µs，标准差 0.2106 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L639-L648)

<a id="run-650"></a> **`mxfp8_quantize`**，m=1024, k=4096, input_dtype=torch.float16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 6.72 µs，标准差 0.1218 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L650-L659)

<a id="run-661"></a> **`mxfp8_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 6.56 µs，标准差 0.1571 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L661-L670)

<a id="run-672"></a> **`mxfp8_quantize`**，m=2048, k=8192, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 14.864 µs，标准差 0.1742 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L672-L681)

<a id="run-683"></a> **`mxfp8_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 6.816 µs，标准差 0.1179 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L683-L694)

<a id="run-696"></a> **`mxfp4_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 48.032 µs，标准差 0.5276 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L696-L702)

<a id="run-704"></a> **`mxfp4_quantize`**，m=2048, k=8192, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 123.456 µs，标准差 1.1042 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L704-L710)

<a id="run-712"></a> **`mxfp4_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=True, allow_output_mismatch=False。`cuda` 中位 48.656 µs，标准差 0.3744 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L712-L720)

<a id="run-722"></a> **`nvfp4_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 7.9835 µs，标准差 0.1245 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L722-L733)

<a id="run-735"></a> **`nvfp4_quantize`**，m=2048, k=8192, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 13.8085 µs，标准差 0.2384 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L735-L746)

<a id="run-748"></a> **`nvfp4_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 8.0 µs，标准差 0.1464 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L748-L759)

<a id="run-761"></a> **`nvfp4_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 3708.8235 µs，标准差 30.0101 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L761-L773)

<a id="run-775"></a> **`nvfp4_quantize`**，m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 8.031 µs，标准差 0.1526 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L775-L786)

<a id="run-788"></a> **`nvfp4_batched_quantize`**，batch_size=4, m=1024, k=4096, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 21.888 µs，标准差 0.1485 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L788-L796)

<a id="run-798"></a> **`nvfp4_batched_quantize`**，batch_size=8, m=2048, k=8192, input_dtype=torch.bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 78.8 µs，标准差 0.6071 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L798-L806)

<a id="run-808"></a> **`nvfp4_batched_quantize`**，batch_size=4, m=1024, k=4096, input_dtype=torch.float16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 19.84 µs，标准差 0.1269 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L808-L816)

<a id="run-818"></a> **`softmax`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 12.064 µs，标准差 0.1553 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L818-L824)

<a id="run-826"></a> **`softmax`**，batch_size=64, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 35.552 µs，标准差 0.397 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L826-L832)

<a id="run-834"></a> **`sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 13.5365 µs，标准差 0.1606 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L834-L840)

<a id="run-842"></a> **`sampling_from_probs`**，batch_size=64, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 42.753 µs，标准差 0.3501 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L842-L848)

<a id="run-850"></a> **`sampling_from_logits`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 16.1925 µs，标准差 0.1322 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L850-L856)

<a id="run-858"></a> **`sampling_from_logits`**，batch_size=64, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 77.84 µs，标准差 0.2849 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L858-L864)

<a id="run-866"></a> **`top_k_sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 149.5995 µs，标准差 0.1935 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L866-L873)

<a id="run-875"></a> **`top_k_sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 498.001 µs，标准差 1.7754 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L875-L882)

<a id="run-884"></a> **`top_p_sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 22.912 µs，标准差 0.2234 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L884-L891)

<a id="run-893"></a> **`top_p_sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 71.664 µs，标准差 0.4847 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L893-L900)

<a id="run-902"></a> **`top_k_top_p_sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 43.568 µs，标准差 0.13 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L902-L911)

<a id="run-913"></a> **`top_k_top_p_sampling_from_logits`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 50.304 µs，标准差 0.1632 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L913-L922)

<a id="run-924"></a> **`min_p_sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 12.7045 µs，标准差 0.1045 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L924-L931)

<a id="run-933"></a> **`min_p_sampling_from_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 41.808 µs，标准差 0.1716 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L933-L940)

<a id="run-942"></a> **`top_k_renorm_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 23.552 µs，标准差 0.1612 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L942-L949)

<a id="run-951"></a> **`top_p_renorm_probs`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 80.48 µs，标准差 0.1572 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L951-L958)

<a id="run-960"></a> **`top_k_mask_logits`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 20.448 µs，标准差 0.1078 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L960-L967)

<a id="run-969"></a> **`chain_speculative_sampling`**，batch_size=16, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 27.168 µs，标准差 0.4524 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L969-L977)

<a id="run-979"></a> **`chain_speculative_sampling`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 78.304 µs，标准差 0.4179 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L979-L987)

<a id="run-989"></a> **`top_k`**，batch_size=32, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 17.552 µs，标准差 0.1478 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L989-L996)

<a id="run-998"></a> **`top_k`**，batch_size=64, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 38.896 µs，标准差 0.1982 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L998-L1005)

<a id="run-1007"></a> **`top_k_page_table_transform`**，batch_size=16, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 8.0005 µs，标准差 0.129 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1007-L1016)

<a id="run-1018"></a> **`top_k_ragged_transform`**，batch_size=16, input_dtype=float32, refcheck=False, allow_output_mismatch=False。`cuda` 中位 7.424 µs，标准差 0.1186 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1018-L1027)

<a id="run-1029"></a> **`apply_rope`**，batch_size=16, num_qo_heads=32, num_kv_heads=8, page_size=16, input_dtype=float16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 122.912 µs，标准差 0.661 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1029-L1041)

<a id="run-1043"></a> **`apply_rope`**，batch_size=32, num_qo_heads=64, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 559.969 µs，标准差 2.2533 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1043-L1055)

<a id="run-1057"></a> **`apply_rope_pos_ids`**，batch_size=16, num_qo_heads=32, num_kv_heads=8, page_size=16, input_dtype=float16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 80.9755 µs，标准差 0.5021 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1057-L1068)

<a id="run-1070"></a> **`apply_rope_pos_ids`**，batch_size=32, num_qo_heads=64, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 412.465 µs，标准差 0.5261 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1070-L1081)

<a id="run-1083"></a> **`apply_llama31_rope`**，batch_size=16, num_qo_heads=32, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 124.2245 µs，标准差 0.4841 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1083-L1098)

<a id="run-1100"></a> **`apply_llama31_rope_pos_ids`**，batch_size=16, num_qo_heads=32, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 81.233 µs，标准差 0.5974 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1100-L1114)

<a id="run-1116"></a> 运行第 1116 行开始，未打印 PERF。有 2 个错误行，首个在 1125。 [运行头](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1116)

<a id="run-1128"></a> 运行第 1128 行开始，未打印 PERF。有 2 个错误行，首个在 1137。 [运行头](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1128)

<a id="run-1140"></a> **`mla_rope_quantize_fp8`**，batch_size=16, num_qo_heads=128, num_kv_heads=128, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 441.457 µs，标准差 1.4416 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1140-L1153)

<a id="run-1155"></a> **`rope_quantize_fp8`**，batch_size=16, num_qo_heads=32, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 82.96 µs，标准差 0.5574 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1155-L1168)

<a id="run-1170"></a> **`rope_quantize_fp8`**，batch_size=32, num_qo_heads=64, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 569.7295 µs，标准差 2.4358 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1170-L1183)

<a id="run-1185"></a> **`rope_quantize_fp8_append_paged_kv_cache`**，batch_size=16, num_qo_heads=32, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 9.7445 µs，标准差 0.1286 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1185-L1207)

<a id="run-1209"></a> **`rope_quantize_fp8_append_paged_kv_cache`**，batch_size=32, num_qo_heads=64, num_kv_heads=8, page_size=16, input_dtype=bfloat16, refcheck=False, allow_output_mismatch=False。`cuda` 中位 26.2405 µs，标准差 0.1665 µs。 [源命令与 PERF](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1209-L1231)

[返回B200 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
