# PORTABLE · 调用与编译的必要条件（16）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-763508a33d7abf"></a> `mat_b.stride(0) != 1`。当 `mat_b.stride(0)` 不等于 `1` 成立时，拒绝或抛错。 [routergemm.py 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/routergemm.py#L41)

<a id="read-f0358d47f87d91"></a> `max_experts_in_selected_groups > 128`。当 `max_experts_in_selected_groups` 大于 `128` 成立时，拒绝或抛错。 [fused_routing_dsv3.py 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/fused_routing_dsv3.py#L84)

<a id="read-a320a5c987c9fb"></a> `maybe_offset_arr.device != device`。当 `maybe_offset_arr.device` 不等于 `device` 成立时，拒绝或抛错。 [sampling.py 第 724 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L724)

<a id="read-f8bb10c9b9b673"></a> `maybe_offset_arr.dtype not in [torch.int64, torch.uint64]`。当 `maybe_offset_arr.dtype` 不属于 `[torch.int64, torch.uint64]` 成立时，拒绝或抛错。 [sampling.py 第 726 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L726)

<a id="read-b0c0d173cc41dd"></a> `maybe_offset_arr.ndim != 1`。当 `maybe_offset_arr.ndim` 不等于 `1` 成立时，拒绝或抛错。 [sampling.py 第 728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L728)

<a id="read-791e85e4ec9e6f"></a> `maybe_seed_arr.device != device`。当 `maybe_seed_arr.device` 不等于 `device` 成立时，拒绝或抛错。 [sampling.py 第 715 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L715)

<a id="read-fe604fcbf93c1a"></a> `maybe_seed_arr.dtype not in [torch.int64, torch.uint64]`。当 `maybe_seed_arr.dtype` 不属于 `[torch.int64, torch.uint64]` 成立时，拒绝或抛错。 [sampling.py 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L717)

<a id="read-c4ad181edbf1b5"></a> `maybe_seed_arr.ndim != 1`。当 `maybe_seed_arr.ndim` 不等于 `1` 成立时，拒绝或抛错。 [sampling.py 第 719 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sampling.py#L719)

<a id="read-2fb005bfe04c55"></a> `md0.day() == day{}`。该模板的必要谓词：`md0.day()` 必须等于 `day{}`。 [ctor.pass.cpp 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.md/time.cal.md.members/ctor.pass.cpp#L38)

<a id="read-1e956184a13440"></a> `md0.month() == month{}`。该模板的必要谓词：`md0.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwd/time.cal.mwd.members/ctor.pass.cpp#L36)

<a id="read-ac8b2e1a04975a"></a> `md0.month() == month{}`。该模板的必要谓词：`md0.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mdlast/ctor.pass.cpp#L33)

<a id="read-236cc4f17ff79a"></a> `md0.month() == month{}`。该模板的必要谓词：`md0.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.md/time.cal.md.members/ctor.pass.cpp#L37)

<a id="read-5ea760fe44782e"></a> `md0.weekday_indexed() == weekday_indexed{}`。该模板的必要谓词：`md0.weekday_indexed()` 必须等于 `weekday_indexed{}`。 [ctor.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwd/time.cal.mwd.members/ctor.pass.cpp#L37)

<a id="read-8b3be967b09e09"></a> `md1.day() == day{4}`。该模板的必要谓词：`md1.day()` 必须等于 `day{4}`。 [ctor.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.md/time.cal.md.members/ctor.pass.cpp#L43)

<a id="read-e4d3c24d363e72"></a> `md1.month() == cuda::std::chrono::January`。该模板的必要谓词：`md1.month()` 必须等于 `cuda::std::chrono::January`。 [ctor.pass.cpp 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwd/time.cal.mwd.members/ctor.pass.cpp#L41)

<a id="read-93863e7bbc799e"></a> `md1.month() == cuda::std::chrono::January`。该模板的必要谓词：`md1.month()` 必须等于 `cuda::std::chrono::January`。 [ctor.pass.cpp 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mdlast/ctor.pass.cpp#L37)

<a id="read-174e16bc72f321"></a> `md1.month() == cuda::std::chrono::January`。该模板的必要谓词：`md1.month()` 必须等于 `cuda::std::chrono::January`。 [ctor.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.md/time.cal.md.members/ctor.pass.cpp#L42)

<a id="read-3a30007f266253"></a> `md1.weekday_indexed() == weekday_indexed{cuda::std::chrono::Friday, 4}`。该模板的必要谓词：`md1.weekday_indexed()` 必须等于 `weekday_indexed{cuda::std::chrono::Friday, 4}`。 [ctor.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwd/time.cal.mwd.members/ctor.pass.cpp#L42)

<a id="read-3e90ca2b55e29f"></a> `mdl.month() == February`。该模板的必要谓词：`mdl.month()` 必须等于 `February`。 [month_day_last.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.operators/month_day_last.pass.cpp#L57)

<a id="read-15df14631ef965"></a> `meta.fallback(query, key, attn_mask, dropout_p)`。当 `meta.fallback(query, key, attn_mask, dropout_p)` 成立时，转到局部返回分支。 [ffpa_attn_interface.py 第 157 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/ffpa_attn_interface.py#L157)

<a id="read-12ce4ffc1557d4"></a> `min(batch_dim, n, *weight.shape) > 65535 * 32`。当 `min(batch_dim, n, *weight.shape)` 大于 `65535 * 32` 成立时，拒绝或抛错。 [fused_dense.py 第 60 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/fused_dense.py#L60)

<a id="read-57a1f3eae33dba"></a> `min(batch_dim, n, *weight1.shape, *weight2.shape) > 65535 * 32`。当 `min(batch_dim, n, *weight1.shape, *weight2.shape)` 大于 `65535 * 32` 成立时，拒绝或抛错。 [fused_dense.py 第 314 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/fused_dense.py#L314)

<a id="read-dee760984f7ccb"></a> `mismatch_pct > max_mismatch_pct`。当 `mismatch_pct` 大于 `max_mismatch_pct` 成立时，返回 False。 [template.py 第 206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L206)

<a id="read-d5ce850bc9bd6a"></a> `mismatch_pct > max_mismatch_pct`。当 `mismatch_pct` 大于 `max_mismatch_pct` 成立时，返回 False。 [template.py 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L215)

<a id="read-fe4514bf3a872c"></a> `mismatch_percent > 1 - percent`。当 `mismatch_percent` 大于 `1 - percent` 成立时，拒绝或抛错。 [trtllm_gen_fused_moe_utils.py 第 2116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2116)

<a id="read-28c57532b4b4d0"></a> `moe_reduction_device_num_experts is None`。当 `moe_reduction_device_num_experts` 对象是 `None` 成立时，拒绝或抛错。 [allreduce.py 第 667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L667)

<a id="read-edf9b61ef3cc9f"></a> `moe_reduction_scale_input is None`。当 `moe_reduction_scale_input` 对象是 `None` 成立时，拒绝或抛错。 [allreduce.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L672)

<a id="read-b32935765c8e93"></a> `month_day_last{month{}}.month() == month{}`。该模板的必要谓词：`month_day_last{month{}}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mdlast/month.pass.cpp#L29)

<a id="read-6623fb30485f59"></a> `month_day{}.day() == day{}`。该模板的必要谓词：`month_day{}.day()` 必须等于 `day{}`。 [day.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.md/time.cal.md.members/day.pass.cpp#L29)

<a id="read-b0e94fa31a2cc3"></a> `month_day{}.month() == month{}`。该模板的必要谓词：`month_day{}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.md/time.cal.md.members/month.pass.cpp#L30)

<a id="read-19423207d19885"></a> `month_weekday_last{month{}, lastTuesday}.weekday_last() == lastTuesday`。该模板的必要谓词：`month_weekday_last{month{}, lastTuesday}.weekday_last()` 必须等于 `lastTuesday`。 [weekday_last.pass.cpp 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/weekday_last.pass.cpp#L36)

<a id="read-2948df02df8e82"></a> `month_weekday_last{month{}, weekday_last{Tuesday}}.month() == month{}`。该模板的必要谓词：`month_weekday_last{month{}, weekday_last{Tuesday}}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/month.pass.cpp#L33)

<a id="read-f96f055f2801ee"></a> `month_weekday{month{}, weekday_indexed{}}.weekday_indexed() == weekday_indexed{}`。该模板的必要谓词：`month_weekday{month{}, weekday_indexed{}}.weekday_indexed()` 必须等于 `weekday_indexed{}`。 [weekday_indexed.pass.cpp 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwd/time.cal.mwd.members/weekday_indexed.pass.cpp#L34)

<a id="read-b33ed8a6ef4ce2"></a> `month_weekday{}.month() == month{}`。该模板的必要谓词：`month_weekday{}.month()` 必须等于 `month{}`。 [month.pass.cpp 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwd/time.cal.mwd.members/month.pass.cpp#L33)

<a id="read-3a50e4c63d474a"></a> `mwdl1.month() == month{}`。该模板的必要谓词：`mwdl1.month()` 必须等于 `month{}`。 [ctor.pass.cpp 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/ctor.pass.cpp#L42)

<a id="read-921e457f335c83"></a> `mwdl1.weekday_last() == weekday_last{Tuesday}`。该模板的必要谓词：`mwdl1.weekday_last()` 必须等于 `weekday_last{Tuesday}`。 [ctor.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/ctor.pass.cpp#L43)

<a id="read-a3c801cd235cbf"></a> `mwdl2.month() == January`。该模板的必要谓词：`mwdl2.month()` 必须等于 `January`。 [ctor.pass.cpp 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/ctor.pass.cpp#L48)

<a id="read-af48f665c7d6be"></a> `mwdl2.weekday_last() == weekday_last{weekday{16}}`。该模板的必要谓词：`mwdl2.weekday_last()` 必须等于 `weekday_last{weekday{16}}`。 [ctor.pass.cpp 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/ctor.pass.cpp#L49)

<a id="read-ef6a690fa67b05"></a> `mwdl3.month() == January`。该模板的必要谓词：`mwdl3.month()` 必须等于 `January`。 [ctor.pass.cpp 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/ctor.pass.cpp#L54)

<a id="read-fa6dc7b3e025da"></a> `mwdl3.weekday_last() == weekday_last{weekday{4}}`。该模板的必要谓词：`mwdl3.weekday_last()` 必须等于 `weekday_last{weekday{4}}`。 [ctor.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/time/time.cal/time.cal.mwdlast/time.cal.mwdlast.members/ctor.pass.cpp#L55)

<a id="read-c53cf40eceb9df"></a> `ncclGinScratchMaxBufsPerPeer_log2 + 1 <= RoundBits`。该模板的必要谓词：`ncclGinScratchMaxBufsPerPeer_log2 + 1` 最大为 `RoundBits`。 [gin_scratch__types.h 第 45 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__types.h#L45)

<a id="read-5fdf9a70ab0eba"></a> `node.name == <literal> and node.store_tensor.shape == problem_size`。当 （`node.name` 等于 `'D'`） 且 （`node.store_tensor.shape` 等于 `problem_size`） 成立时，返回 True。 [store_nodes.py 第 82 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/store_nodes.py#L82)

<a id="read-adc554cd0b601e"></a> `norm_out.device != device`。当 `norm_out.device` 不等于 `device` 成立时，拒绝或抛错。 [__init__.py 第 1024 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1024)

<a id="read-94285cdbb9a969"></a> `norm_out.dtype != expected_norm_dtype`。当 `norm_out.dtype` 不等于 `expected_norm_dtype` 成立时，拒绝或抛错。 [__init__.py 第 1020 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1020)

<a id="read-424b584efdf663"></a> `not (is_deepseek_dimensions or is_smaller_mla_dimensions)`。当 以下条件不成立（（`is_deepseek_dimensions`） 或 （`is_smaller_mla_dimensions`）） 成立时，拒绝或抛错。 [_core.py 第 660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L660)

<a id="read-9254359774d372"></a> `not (len(layout) == 3 and all((c in <literal> for c in layout)))`。当 以下条件不成立（（`len(layout)` 等于 `3`） 且 （`all((c in 'nt' for c in layout))`）） 成立时，拒绝或抛错。 [heuristics.py 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L177)

<a id="read-b2f208a67a398b"></a> `not (len(layout) == 3 and all((c in <literal> for c in layout)))`。当 以下条件不成立（（`len(layout)` 等于 `3`） 且 （`all((c in 'nt' for c in layout))`）） 成立时，拒绝或抛错。 [heuristics.py 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L177)

<a id="read-90b203cbae972a"></a> `not CONDITION_RE.search(text) and (not MECHANISM_RE.search(text))`。当 （以下条件不成立（`CONDITION_RE.search(text)`）） 且 （以下条件不成立（`MECHANISM_RE.search(text)`）） 成立时，转到局部返回分支。 [partition.py 第 84 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/partition.py#L84)

<a id="read-cfa21bec4c525e"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5239)

<a id="read-3916ee349b93bd"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5760 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5760)

<a id="read-9682f638f86b5d"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5826 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L5826)

<a id="read-75df7d6c31589a"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5239)

<a id="read-7b2d1c2fd375ae"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5760 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5760)

<a id="read-6204b99cf1d650"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5826 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L5826)

<a id="read-34f13055044d5c"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5239 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5239)

<a id="read-e2054ce0096ca7"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5760 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5760)

<a id="read-811f17bb903b90"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5826 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L5826)

<a id="read-62a3001d9896e8"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5239 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5239)

<a id="read-500ef7972dc6c4"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5760 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5760)

<a id="read-360b2834a9585e"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5826 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L5826)

<a id="read-aef3cc5214963d"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5246 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5246)

<a id="read-432646b80c99b3"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5767 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L5767)

<a id="read-0def8d7f5b03c2"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5239 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5239)

<a id="read-3be4f152984ba4"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5760 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5760)

<a id="read-eaaf8bb9e9d722"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5826 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L5826)

<a id="read-9b15c045f473ea"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5239 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5239)

<a id="read-8e3f5ca81e8339"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5760 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5760)

<a id="read-e850abf7d3c9d7"></a> `not CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`。当 以下条件不成立（`CudaToolkitVersionSatisfies(cuda_version, 12, 3 if is_grouped(gemm_kind) else 0)`） 成立时，转到局部返回分支。 [generator.py 第 5826 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L5826)

<a id="read-57be7edc7bb619"></a> `not FACT_CONDITION_RE.search(text) and (not FACT_MECHANISM_RE.search(text))`。当 （以下条件不成立（`FACT_CONDITION_RE.search(text)`）） 且 （以下条件不成立（`FACT_MECHANISM_RE.search(text)`）） 成立时，返回预设值。 [partition.py 第 83 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/partition.py#L83)

<a id="read-f42a23f61d172d"></a> `not _FFPA_SMALL_HEAD_DIM_MIN <= head_dim <= _ATEN_SMALL_HEAD_DIM_MAX`。当 以下条件不成立（`_FFPA_SMALL_HEAD_DIM_MIN` 不超过 `head_dim` 不超过 `_ATEN_SMALL_HEAD_DIM_MAX`） 成立时，返回 False。 [functional.py 第 61 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L61)

<a id="read-5ed7760b62243e"></a> `not all([hidden_size, num_layers, num_heads, num_kv_heads, dtype_size])`。当 以下条件不成立（`all([hidden_size, num_layers, num_heads, num_kv_heads, dtype_size])`） 成立时，拒绝或抛错。 [inference_workload_matgen.py 第 605 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/test/inference_workload_matgen.py#L605)

<a id="read-02a005a06d0b28"></a> `not allow_indivisible_run_count and run_cnt % self.num_tests != 0`。当 （以下条件不成立（`allow_indivisible_run_count`）） 且 （`run_cnt % self.num_tests` 不等于 `0`） 成立时，拒绝或抛错。 [bench.py 第 66 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/kernelkit/bench.py#L66)

<a id="read-25ff9974a1bc8d"></a> `not arch`。当 以下条件不成立（`arch`） 成立时，返回 None。 [test_query_wiki.py 第 118 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/test_query_wiki.py#L118)

<a id="read-40d3e10d5359fc"></a> `not arch`。当 以下条件不成立（`arch`） 成立时，返回 None。 [test_query_wiki.py 第 128 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/test_query_wiki.py#L128)

<a id="read-7778b587cc2e24"></a> `not archive_matches(descriptor, item)`。当 以下条件不成立（`archive_matches(descriptor, item)`） 成立时，拒绝或抛错。 [source_archives.py 第 72 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/gateway/source_archives.py#L72)

<a id="read-33cb223eaa709a"></a> `not archs`。当 以下条件不成立（`archs`） 成立时，拒绝或抛错。 [env.py 第 186 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/env.py#L186)

<a id="read-78df3b217e8854"></a> `not archs`。当 以下条件不成立（`archs`） 成立时，返回预设值。 [config.py 第 229 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L229)

<a id="read-c1594d8a3b9494"></a> `not archs`。当 以下条件不成立（`archs`） 成立时，返回预设值。 [config.py 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/test/config.py#L250)

<a id="read-aa8e1614bf959f"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [attention.py 第 778 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L778)

<a id="read-6ea2448745f8e6"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [attention.py 第 1496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L1496)

<a id="read-328c56c5f45b89"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [attention.py 第 2175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2175)

<a id="read-64980fa6f6d136"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [attention.py 第 2723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/attention.py#L2723)

<a id="read-19f0fba330d124"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [mamba.py 第 577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/mamba.py#L577)

<a id="read-bed68f28e96f39"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [quantization.py 第 350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L350)

<a id="read-3ddb50f6b9c75a"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [quantization.py 第 532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/quantization.py#L532)

<a id="read-a8b24baffbf71d"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L282)

<a id="read-ce55587a1bdc60"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 1150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L1150)

<a id="read-63f5e20a9fcec7"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 1293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L1293)

<a id="read-5811fd1042dc6c"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 1424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L1424)

<a id="read-f530b64c975494"></a> `not args.allow_output_mismatch`。当 以下条件不成立（`args.allow_output_mismatch`） 成立时，拒绝或抛错。 [sampling.py 第 1441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/sampling.py#L1441)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
