# 分组 GEMM、mask 与量化合同

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="bf16-gemm"></a>

## bf16_gemm

以 FP32 参考沿 K 规约；按合同可加 alpha/C，最后转回 D 并作原位写。 调用定位到 solution.py 第 122 行；self.native.bf16_gemm_nt@123。参考位置 reference.py:18。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="bf16-grouped-gemm"></a>

## bf16_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 121 行；_call→self.native.m_grouped_bf16_gemm_nt_contiguous@119。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="bf16-grouped-gemm-masked"></a>

## bf16_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 2393 行；self._slow@2425。参考位置 reference.py:15。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="bf16-nvfp4-gemm"></a>

## bf16_nvfp4_gemm

参考在 K 方向每 16 个值展开 scale。helper 定义的 swizzled 默认 True，第 11 行实际传 False。先解码 packed 权重，再与 BF16 激活相乘，核最终写回。 调用定位到 solution.py 第 77 行；self._mm@111。参考位置 reference.py:19。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="fp8-mxfp4-gemm"></a>

## fp8_mxfp4_gemm

分别解码 FP8 激活与 packed FP4 权重的 scale，再按 mk,nk→mn 相乘，参考与候选独立。 调用定位到 solution.py 第 126 行；_call→self.native.fp8_fp4_gemm_nt@124。参考位置 reference.py:18。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fp8-mxfp4-grouped-gemm"></a>

## fp8_mxfp4_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fp8-mxfp4-grouped-gemm-masked"></a>

## fp8_mxfp4_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 116 行；self._fn@132。参考位置 reference.py:15。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="fp8-scaled-gemm"></a>

## fp8_scaled_gemm

A scale 沿 K 以 128 重复，B scale 在两维各以 128 扩展，再计算 FP32 矩阵积。 调用定位到 solution.py 第 44 行；self._ext.fp8_scaled_gemm@53。参考位置 reference.py:11。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fp8-scaled-grouped-gemm"></a>

## fp8_scaled_grouped_gemm

由每组的边界定位该组行，空分段跳过；按该权重布局分别解码 A/B，再计算该组输出。 调用定位到 solution.py 第 253 行；self._try6@276。参考位置 reference.py:26。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="mxfp4-grouped-gemm"></a>

## mxfp4_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="mxfp4-grouped-gemm-masked"></a>

## mxfp4_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128。参考位置 reference.py:15。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="mxfp8-gemm"></a>

## mxfp8_gemm

对 FP8 A/B 各自在 K 方向展开 scale，按 FP32 矩阵积计算，最后回到 D 的 dtype。 调用定位到 solution.py 第 53 行；self.ext.mxfp8_gemm@65。参考位置 reference.py:18。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="mxfp8-grouped-gemm"></a>

## mxfp8_grouped_gemm

按 psum 边界或每行的 expert 映射找该组 A 行，和该组权重沿 K 相乘；各组行数可不同。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_contiguous@128。参考位置 reference.py:21。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="mxfp8-grouped-gemm-masked"></a>

## mxfp8_grouped_gemm_masked

每个 expert 在独立输入平面只处理有效行，分别与该 expert 的 B 做 K 规约；检查无效行的合同和输出 buffer。 调用定位到 solution.py 第 130 行；_call→self.native.m_grouped_fp8_fp4_gemm_nt_masked@128。参考位置 reference.py:15。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

编辑原证索引。[r11_a_operator_paths.tsv](../../../r11_a_operator_paths.tsv) · [r11_a_operators.tsv](../../../r11_a_operators.tsv) · [r12_b_contracts.tsv](../../../r12_b_contracts.tsv) · [r11_b_private_contracts.tsv](../../../r11_b_private_contracts.tsv)
