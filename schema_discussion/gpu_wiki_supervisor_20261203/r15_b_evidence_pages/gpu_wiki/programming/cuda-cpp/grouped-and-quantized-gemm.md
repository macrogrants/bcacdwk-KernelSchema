# 分组 GEMM、mask 与量化合同



<a id="bf16-gemm"></a>

## bf16_gemm

以 FP32 参考沿 K 规约；按合同可加 alpha/C，最后转回 D 并作原位写。 调用定位到 solution.py 第 122 行；self.native.bf16_gemm_nt@123。参考位置 reference.py:18。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-bf16-gemm"></a>

**输入和输出控制。** 用两个彼此不同的 B 行与同一 A 行求点积。令 C 非零并保留调用前副本，分别测试 alpha 和无 C 两个分支；函数原位写 D，参考返回 None。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, c, compiled_dims, alpha`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_gemm`，参考 `reference.py` 第 18–23 行，SHA-256 `e98c4dde34e83d59f0d8dcddcf003f15f290d28d362e1d3bd684671db5efe1d9`。

候选正常入口 `candidate/solution.py`:122，连接到 `self.native.bf16_gemm_nt@123`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="bf16-grouped-gemm"></a>

## bf16_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 121 行；_call→self.native.m_grouped_bf16_gemm_nt_contiguous@119。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-bf16-grouped-gemm"></a>

**输入和输出控制。** 令相邻两个分段边界相等，构造空 expert，再给下一个 expert 与前一个明显不同的权重。逐行按真实段的 expert 与该组 B 收缩 K，核边界行。采用每行 group ID 的入口时须按原 ID 分组。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, grouped_layout, compiled_dims, use_psum_layout, ensure_zero_padding, expected_m_for_psum_layout`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/bf16_grouped_gemm`，参考 `reference.py` 第 21–26 行，SHA-256 `0197fbc6c45ca012534c76754cbfbd612956bcc819cf84470142758f56f48a67`。

候选正常入口 `candidate/solution.py`:121，连接到 `_call→self.native.m_grouped_bf16_gemm_nt_contiguous@119`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="bf16-grouped-gemm-masked"></a>

## bf16_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 2393 行；self._slow@2425。参考位置 reference.py:15。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-bf16-grouped-gemm-masked"></a>

**输入和输出控制。** 取两个 expert，令第一个有效行数为 0，第二个有效行数介于 0 与容量之间。在 D 预填哨兵，只对第二组有效前缀算 A 乘 B 转置；执行后既查结果又查所有无效行仍是哨兵。改变 expected_m 不改变参考的有效行数。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, masked_m, expected_m, compiled_dims`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/bf16_grouped_gemm_masked`，参考 `reference.py` 第 15–21 行，SHA-256 `c7540b9a4d888fd528ff4d152627ead2ad72ad54269e50a99bc104ffe7f7890b`。

候选正常入口 `candidate/solution.py`:2393，连接到 `self._slow@2425；self._gs@2404；self._auto_flags@2415；masked_m.data_ptr@2405；a.data_ptr@2406；b.data_ptr@2407；d.data_ptr@2408；a.get_device@2404；l3@2416；l2@2420`。构建入口 `solution.py:1886`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#bf16-grouped-gemm-masked)

<a id="bf16-nvfp4-gemm"></a>

## bf16_nvfp4_gemm

参考在 K 方向每 16 个值展开 scale。helper 定义的 swizzled 默认 True，第 11 行实际传 False。先解码 packed 权重，再与 BF16 激活相乘，核最终写回。 调用定位到 solution.py 第 77 行；self._mm@111。参考位置 reference.py:19。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-bf16-nvfp4-gemm"></a>

**输入和输出控制。** 合成一行仅低半字节非零的权重并给相邻 K16 组不同 scale。该参考调用的 swizzled=False；先核两组解码，再比较写回 out 及返回的 out。

此题参考 返回 `out`。传参顺序为 `a, b, b_descale, alpha`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm`，参考 `reference.py` 第 19–24 行，SHA-256 `d02118af40a0287a963e9f45cf213e17f835025ecf59ee9bcf36212c5a3d6925`。

候选正常入口 `candidate/solution.py`:77，连接到 `self._mm@111；self._seen.get@95；self._graphs.values@109；torch.empty@82；_get_ext@80；alpha.data_ptr@86；a.data_ptr@87；b.data_ptr@87；b_descale.data_ptr@87；out.data_ptr@87；g.replay@92；torch.cuda.CUDAGraph@99；torch.cuda.graph@100；sum@109`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#bf16-nvfp4-gemm)

<a id="fp8-mxfp4-gemm"></a>

## fp8_mxfp4_gemm

分别解码 FP8 激活与 packed FP4 权重的 scale，再按 mk,nk→mn 相乘，参考与候选独立。 调用定位到 solution.py 第 126 行；_call→self.native.fp8_fp4_gemm_nt@124。参考位置 reference.py:18。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-fp8-mxfp4-gemm"></a>

**输入和输出控制。** 相邻 K32 scale 设为不同值，构造 A、B 的非零分量只在第二组相遇。先在 FP32 中按该组的两个 scale 还原点积，再按调用约定处理 alpha/C 和输出转换；交换 scale 顺序应当改变结果。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, c, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast, alpha`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/fp8_mxfp4_gemm`，参考 `reference.py` 第 18–23 行，SHA-256 `9670c588cdc4446448befb60fd49715da2f88d106e9df71c50aab9b4c43a29ef`。

候选正常入口 `candidate/solution.py`:126，连接到 `_call→self.native.fp8_fp4_gemm_nt@124`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fp8-mxfp4-grouped-gemm"></a>

## fp8_mxfp4_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-fp8-mxfp4-grouped-gemm"></a>

**输入和输出控制。** 令相邻两个分段边界相等，构造空 expert，再给下一个 expert 与前一个明显不同的权重。逐行按真实段的 expert 与该组 B 收缩 K，核边界行。采用每行 group ID 的入口时须按原 ID 分组。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, grouped_layout, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast, use_psum_layout, ensure_zero_padding, expected_m_for_psum_layout`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_mxfp4_grouped_gemm`，参考 `reference.py` 第 21–26 行，SHA-256 `9de3d116c8bd69a21ab00ace7e98cb138e35d109f05d2d39c971d1b95789bef4`。

候选正常入口 `candidate/solution.py`:130，连接到 `_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fp8-mxfp4-grouped-gemm-masked"></a>

## fp8_mxfp4_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 116 行；self._fn@132。参考位置 reference.py:15。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fp8-mxfp4-grouped-gemm-masked"></a>

**输入和输出控制。** 取两个 expert，令第一个有效行数为 0，第二个有效行数介于 0 与容量之间。在 D 预填哨兵，只对第二组有效前缀算 A 乘 B 转置；执行后既查结果又查所有无效行仍是哨兵。改变 expected_m 不改变参考的有效行数。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, masked_m, expected_m, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked`，参考 `reference.py` 第 15–21 行，SHA-256 `8789f550f67455db7b016db1f9a4ffc8b1b57c0761f840a66d7d95016e5d92ea`。

候选正常入口 `candidate/solution.py`:116，连接到 `self._fn@132；self._validate@124；aq.data_ptr@120；asf.data_ptr@120；bq.data_ptr@120；bsf.data_ptr@120；d.data_ptr@121；masked_m.data_ptr@121；_raw_stream@132`。构建入口 `solution.py:44`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fp8-mxfp4-grouped-gemm-masked)

<a id="fp8-scaled-gemm"></a>

## fp8_scaled_gemm

A scale 沿 K 以 128 重复，B scale 在两维各以 128 扩展，再计算 FP32 矩阵积。 调用定位到 solution.py 第 44 行；self._ext.fp8_scaled_gemm@53。参考位置 reference.py:11。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-fp8-scaled-gemm"></a>

**输入和输出控制。** 取跨 128 边界的 A 行和 B 权重块，令相邻 scale 为不同的二次幂。展开后以 FP32 规约；在最终转换前比较参考，能区分把 B 的二维缩放误用为每行缩放。

此题参考 返回 `out`。传参顺序为 `a, b, a_scale, b_scale, scale_major_mode, mma_sm, scale_granularity_mnk, out, out_dtype, backend`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/fp8_scaled_gemm`，参考 `reference.py` 第 11–16 行，SHA-256 `cd9e394fd4d1e2f584fbac25565d1bbafe89e02f30b216484b08dc885ccf646b`。

候选正常入口 `candidate/solution.py`:44，连接到 `self._ext.fp8_scaled_gemm@53；torch.empty@52`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fp8-scaled-grouped-gemm"></a>

## fp8_scaled_grouped_gemm

由每组的边界定位该组行，空分段跳过；按该权重布局分别解码 A/B，再计算该组输出。 调用定位到 solution.py 第 253 行；self._try6@276。参考位置 reference.py:26。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fp8-scaled-grouped-gemm"></a>

**输入和输出控制。** 令相邻两个分段边界相等，构造空 expert，再给下一个 expert 与前一个明显不同的权重。逐行按真实段的 expert 与该组 B 收缩 K，核边界行。采用每行 group ID 的入口时须按原 ID 分组。

此题参考 返回 `out`。传参顺序为 `a, b, a_scale, b_scale, m_indptr, scale_granularity_mnk, scale_major_mode, mma_sm, out, out_dtype, backend, segment_alignment`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm`，参考 `reference.py` 第 26–31 行，SHA-256 `304a60ad870b5282b0d1431c95b769b079ccc2249bddce371db2c024af7a2c78`。

候选正常入口 `candidate/solution.py`:253，连接到 `self._try6@276；self._validate@284；self._launch@285；self._stream@330；self._fn@331；self._store_memo@290；torch.empty@273；a.data_ptr@285；b.data_ptr@285；a_scale.data_ptr@285；b_scale.data_ptr@286；m_indptr.data_ptr@286；out.data_ptr@286；ctypes.c_int@314；mid.append@317`。构建入口 `solution.py:50`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fp8-scaled-grouped-gemm)

<a id="mxfp4-grouped-gemm"></a>

## mxfp4_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-mxfp4-grouped-gemm"></a>

**输入和输出控制。** 令相邻两个分段边界相等，构造空 expert，再给下一个 expert 与前一个明显不同的权重。逐行按真实段的 expert 与该组 B 收缩 K，核边界行。采用每行 group ID 的入口时须按原 ID 分组。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, grouped_layout, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast, use_psum_layout, ensure_zero_padding, expected_m_for_psum_layout`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/mxfp4_grouped_gemm`，参考 `reference.py` 第 21–26 行，SHA-256 `d7402872eabfd03fc3e5eea814813cb76f318b11d42edb0a42eb07bc021ec21d`。

候选正常入口 `candidate/solution.py`:130，连接到 `_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="mxfp4-grouped-gemm-masked"></a>

## mxfp4_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128。参考位置 reference.py:15。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-mxfp4-grouped-gemm-masked"></a>

**输入和输出控制。** 取两个 expert，令第一个有效行数为 0，第二个有效行数介于 0 与容量之间。在 D 预填哨兵，只对第二组有效前缀算 A 乘 B 转置；执行后既查结果又查所有无效行仍是哨兵。改变 expected_m 不改变参考的有效行数。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, masked_m, expected_m, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/mxfp4_grouped_gemm_masked`，参考 `reference.py` 第 15–21 行，SHA-256 `84a2cac7951af7a25dbe63aceb26b50b511df66b0c54a5884193e2ad95e8cca7`。

候选正常入口 `candidate/solution.py`:130，连接到 `_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="mxfp8-gemm"></a>

## mxfp8_gemm

对 FP8 A/B 各自在 K 方向展开 scale，按 FP32 矩阵积计算，最后回到 D 的 dtype。 调用定位到 solution.py 第 53 行；self.ext.mxfp8_gemm@65。参考位置 reference.py:18。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-mxfp8-gemm"></a>

**输入和输出控制。** 相邻 K32 scale 设为不同值，构造 A、B 的非零分量只在第二组相遇。先在 FP32 中按该组的两个 scale 还原点积，再按调用约定处理 alpha/C 和输出转换；交换 scale 顺序应当改变结果。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, c, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast, alpha`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp8_gemm`，参考 `reference.py` 第 18–23 行，SHA-256 `f7c0ed1d792b9ecbc3d78a2d67c30bb44945646fe2c49c4f896d4ac2d16dcc3b`。

候选正常入口 `candidate/solution.py`:53，连接到 `self.ext.mxfp8_gemm@65`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#mxfp8-gemm)

<a id="mxfp8-grouped-gemm"></a>

## mxfp8_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-mxfp8-grouped-gemm"></a>

**输入和输出控制。** 令相邻两个分段边界相等，构造空 expert，再给下一个 expert 与前一个明显不同的权重。逐行按真实段的 expert 与该组 B 收缩 K，核边界行。采用每行 group ID 的入口时须按原 ID 分组。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, grouped_layout, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast, use_psum_layout, ensure_zero_padding, expected_m_for_psum_layout`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/mxfp8_grouped_gemm`，参考 `reference.py` 第 21–26 行，SHA-256 `8342383a409003c543fc94a2738d4e0c3f2eb6af0f8506bb27358dfac7f77a0c`。

候选正常入口 `candidate/solution.py`:130，连接到 `_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="mxfp8-grouped-gemm-masked"></a>

## mxfp8_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128。参考位置 reference.py:15。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

[返回 GPU Wiki 目录](../../README.md#by-problem)

<a id="acceptance-mxfp8-grouped-gemm-masked"></a>

**输入和输出控制。** 取两个 expert，令第一个有效行数为 0，第二个有效行数介于 0 与容量之间。在 D 预填哨兵，只对第二组有效前缀算 A 乘 B 转置；执行后既查结果又查所有无效行仍是哨兵。改变 expected_m 不改变参考的有效行数。

此题参考 原位写缓冲区，返回 None。传参顺序为 `a, b, d, masked_m, expected_m, recipe, recipe_a, recipe_b, compiled_dims, disable_ue8m0_cast`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/mxfp8_grouped_gemm_masked`，参考 `reference.py` 第 15–21 行，SHA-256 `57dbd184a39afa7f1ea6c56f31a5a8ef03e963aa16b0dd1f5fd29969594775ad`。

候选正常入口 `candidate/solution.py`:130，连接到 `_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128`。构建入口 `solution.py:17`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。
