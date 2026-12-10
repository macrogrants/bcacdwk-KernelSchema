# 分组和量化 GEMM · 怎样验 scale 与回写

分组先确认 E 组权重怎样对应 A/D 的行。contiguous 入口用组前缀或行→expert 映射；masked 入口的每个 expert 有独立平面，有效行以 masked_m[e] 指定。例：两个 expert 容量皆为 4，masked_m=[0,2]。D 先填哨兵，参考只允许改第二组的第 0、1 行，既检查点积也检查余下六行。dense 题还要分别试 alpha、旧 C 和输出 dtype。

**受众和回源。** 这是原算子包用户可用的合同摘要，人工输入可自行构造。下文参考位置相对 `kernel_wiki/aka-cuda-operators-20261030/operators/`，固定树 `448ab852500e244b07dff024418c27e6d097f320`。原输入、原始时长和部署字段仍在原权限位置。

<a id="bf16-gemm"></a> <a id="acceptance-bf16-gemm"></a> **`bf16_gemm`**。A、B 用 BF16，参考在 FP32 沿 K 规约；alpha、可选 C 在最后转换前作用于结果。保留调用前的 C 以测试别名。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/dense/bf16_gemm/problem/reference.py:18`，候选 `solution.py:122` → `self.native.bf16_gemm_nt@123`。

<a id="bf16-grouped-gemm"></a> <a id="acceptance-bf16-grouped-gemm"></a> **`bf16_grouped_gemm`**。以 BF16 A/B 直接规约。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/grouped/bf16_grouped_gemm/problem/reference.py:21`，候选 `solution.py:121` → `_call→self.native.m_grouped_bf16_gemm_nt_contiguous@119`。

<a id="bf16-grouped-gemm-masked"></a> <a id="acceptance-bf16-grouped-gemm-masked"></a> **`bf16_grouped_gemm_masked`**。以 BF16 A/B 直接规约。只写 d[e,:masked_m[e]]，未选行必须保留。 原位写指定输出，返回 None。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#bf16-grouped-gemm-masked)

原包 `gemm/grouped_masked/bf16_grouped_gemm_masked/problem/reference.py:15`，候选 `solution.py:2393` → `self._slow@2425；self._gs@2404；self._auto_flags@2415；masked_m.data_ptr@2405；a.data_ptr@2406；b.data_ptr@2407；d.data_ptr@2408；a.get_device@2404；l3@2416；l2@2420`。

<a id="bf16-nvfp4-gemm"></a> <a id="acceptance-bf16-nvfp4-gemm"></a> **`bf16_nvfp4_gemm`**。A 是 BF16；B 的每个字节先取低 nibble，再取高 nibble，按 K16 广播 scale。帮助函数的 swizzled 默认 True，实际参考调用显式为 False。换编码时要验证这一支。 返回输出 tensor。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#bf16-nvfp4-gemm)

原包 `gemm/dense/bf16_nvfp4_gemm/problem/reference.py:19`，候选 `solution.py:77` → `self._mm@111；self._seen.get@95；self._graphs.values@109；torch.empty@82；_get_ext@80；alpha.data_ptr@86；a.data_ptr@87；b.data_ptr@87；b_descale.data_ptr@87；out.data_ptr@87；g.replay@92；torch.cuda.CUDAGraph@99；torch.cuda.graph@100；sum@109`。

<a id="fp8-mxfp4-gemm"></a> <a id="acceptance-fp8-mxfp4-gemm"></a> **`fp8_mxfp4_gemm`**。激活为 FP8，权重为 packed FP4。分别按本操作数的 K32 scale 解码后计算 mk,nk→mn；相同缩放长度并不令 A/B 的字节表示相同。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/dense/fp8_mxfp4_gemm/problem/reference.py:18`，候选 `solution.py:126` → `_call→self.native.fp8_fp4_gemm_nt@124`。

<a id="fp8-mxfp4-grouped-gemm"></a> <a id="acceptance-fp8-mxfp4-grouped-gemm"></a> **`fp8_mxfp4_grouped_gemm`**。FP8 A × MXFP4 packed B，A/B 的缩放沿 K32 展开。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/grouped/fp8_mxfp4_grouped_gemm/problem/reference.py:21`，候选 `solution.py:130` → `_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128`。

<a id="fp8-mxfp4-grouped-gemm-masked"></a> <a id="acceptance-fp8-mxfp4-grouped-gemm-masked"></a> **`fp8_mxfp4_grouped_gemm_masked`**。FP8 A × MXFP4 packed B，A/B 的缩放沿 K32 展开。只写 d[e,:masked_m[e]]，未选行必须保留。 原位写指定输出，返回 None。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fp8-mxfp4-grouped-gemm-masked)

原包 `gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked/problem/reference.py:15`，候选 `solution.py:116` → `self._fn@132；self._validate@124；aq.data_ptr@120；asf.data_ptr@120；bq.data_ptr@120；bsf.data_ptr@120；d.data_ptr@121；masked_m.data_ptr@121；_raw_stream@132`。

<a id="fp8-scaled-gemm"></a> <a id="acceptance-fp8-scaled-gemm"></a> **`fp8_scaled_gemm`**。A 的 scale 沿 K 以 128 重复；B 的 scale 在两个维度都以 128 展开。不要把 B 误当每行一个标量。 返回输出 tensor。 原采样验收。

原包 `gemm/dense/fp8_scaled_gemm/problem/reference.py:11`，候选 `solution.py:44` → `self._ext.fp8_scaled_gemm@53；torch.empty@52`。

<a id="fp8-scaled-grouped-gemm"></a> <a id="acceptance-fp8-scaled-grouped-gemm"></a> **`fp8_scaled_grouped_gemm`**。用 m_indptr 的相邻边界选当前 expert，空段跳过。源参考按被选的表示分别用 128 分块的 FP8 scale 或 K16 的 packed 解码帮助函数。改变 scale_major_mode 时核物理 stride。 返回输出 tensor。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fp8-scaled-grouped-gemm)

原包 `gemm/grouped/fp8_scaled_grouped_gemm/problem/reference.py:26`，候选 `solution.py:253` → `self._try6@276；self._validate@284；self._launch@285；self._stream@330；self._fn@331；self._store_memo@290；torch.empty@273；a.data_ptr@285；b.data_ptr@285；a_scale.data_ptr@285；b_scale.data_ptr@286；m_indptr.data_ptr@286；out.data_ptr@286；ctypes.c_int@314；mid.append@317`。

<a id="mxfp4-grouped-gemm"></a> <a id="acceptance-mxfp4-grouped-gemm"></a> **`mxfp4_grouped_gemm`**。A/B 都是 packed MXFP4，分别按 K32 解码 scale。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/grouped/mxfp4_grouped_gemm/problem/reference.py:21`，候选 `solution.py:130` → `_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128`。

<a id="mxfp4-grouped-gemm-masked"></a> <a id="acceptance-mxfp4-grouped-gemm-masked"></a> **`mxfp4_grouped_gemm_masked`**。A/B 都是 packed MXFP4，分别按 K32 解码 scale。只写 d[e,:masked_m[e]]，未选行必须保留。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/grouped_masked/mxfp4_grouped_gemm_masked/problem/reference.py:15`，候选 `solution.py:130` → `_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128`。

<a id="mxfp8-gemm"></a> <a id="acceptance-mxfp8-gemm"></a> **`mxfp8_gemm`**。A/B 均从 FP8 和各自的 K32 scale 还原。输出写入传入的 D，须按目的 dtype 在最终步骤转换。 原位写指定输出，返回 None。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#mxfp8-gemm)

原包 `gemm/dense/mxfp8_gemm/problem/reference.py:18`，候选 `solution.py:53` → `self.ext.mxfp8_gemm@65`。

<a id="mxfp8-grouped-gemm"></a> <a id="acceptance-mxfp8-grouped-gemm"></a> **`mxfp8_grouped_gemm`**。A/B 均由 MXFP8 的 K32 scale 恢复。按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/grouped/mxfp8_grouped_gemm/problem/reference.py:21`，候选 `solution.py:130` → `_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128`。

<a id="mxfp8-grouped-gemm-masked"></a> <a id="acceptance-mxfp8-grouped-gemm-masked"></a> **`mxfp8_grouped_gemm_masked`**。A/B 均由 MXFP8 的 K32 scale 恢复。只写 d[e,:masked_m[e]]，未选行必须保留。 原位写指定输出，返回 None。 原采样验收。

原包 `gemm/grouped_masked/mxfp8_grouped_gemm_masked/problem/reference.py:15`，候选 `solution.py:130` → `_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128`。

[按编程问题回目录](../../README.md#by-problem)
