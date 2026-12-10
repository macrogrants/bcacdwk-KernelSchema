# 递推算子的序列边界与 state 写回

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="gdn-conv-mtp-bf16-state-bf16"></a>

## gdn_conv_mtp_bf16_state_bf16

先更新卷积上下文并处理门控，再做逐 token recurrent state 更新；MTP 需比较输出与所有合同要求的状态写回。 调用定位到 solution.py 第 2149 行；_EXT.gdn_forward@2168。参考位置 reference.py:81。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="gdn-conv-mtp-bf16-state-fp32"></a>

## gdn_conv_mtp_bf16_state_fp32

先更新卷积上下文并处理门控，再做逐 token recurrent state 更新；MTP 需比较输出与所有合同要求的状态写回。 调用定位到 solution.py 第 50 行；self._conv@64。参考位置 reference.py:81。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="gdn-decode-core-bf16-state-fp32"></a>

## gdn_decode_core_bf16_state_fp32

单步更新 FP32 recurrent state 并导出当前输出；门控、归一化和 state buffer 的别名须一起核。 调用定位到 solution.py 第 1150 行；self._cache.get@1157。参考位置 reference.py:7。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="gdn-postconv-mtp-bf16-state-bf16"></a>

## gdn_postconv_mtp_bf16_state_bf16

使用已经过卷积的输入，展开 head 映射并做门控/衰减更新，比较输出和指定精度的持久 state。 调用定位到 solution.py 第 94 行；_RUN@114。参考位置 reference.py:8。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="gdn-postconv-mtp-bf16-state-fp32"></a>

## gdn_postconv_mtp_bf16_state_fp32

使用已经过卷积的输入，展开 head 映射并做门控/衰减更新，比较输出和指定精度的持久 state。 调用定位到 solution.py 第 48 行；self._post@55。参考位置 reference.py:8。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="gdn-prefill-bf16-state-bf16"></a>

## gdn_prefill_bf16_state_bf16

沿每段 token 的递推作为 oracle，按序列边界和初始 state 比对每个 token 输出以及最终 state；存储精度依该题。 调用定位到 solution.py 第 52 行；ext.gdn_forward@66。参考位置 reference.py:35。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="gdn-prefill-bf16-state-fp32"></a>

## gdn_prefill_bf16_state_fp32

沿每段 token 的递推作为 oracle，按序列边界和初始 state 比对每个 token 输出以及最终 state；存储精度依该题。 调用定位到 solution.py 第 31 行；_device_facts@65。参考位置 reference.py:35。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="kda-raw-prefill-state-bf16"></a>

## kda_raw_prefill_state_bf16

从原始门控输入开始计算 KDA 的分段递推并写回最终状态，评测须含前处理和状态更新。 调用定位到 solution.py 第 28 行；_kda_plan@107。参考位置 reference.py:44。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

编辑原证索引。[r11_a_operator_paths.tsv](../../../r11_a_operator_paths.tsv) · [r11_a_operators.tsv](../../../r11_a_operators.tsv) · [r12_b_contracts.tsv](../../../r12_b_contracts.tsv) · [r11_b_private_contracts.tsv](../../../r11_b_private_contracts.tsv)
