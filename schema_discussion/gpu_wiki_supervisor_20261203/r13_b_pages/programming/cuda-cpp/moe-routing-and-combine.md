# MoE 路由、专家计算与结果合并

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="bf16-fused-moe"></a>

## bf16_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 146 行；_call→self.native.bf16_mega_moe@144。参考位置 reference.py:80。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fp8-mxfp4-fused-moe"></a>

## fp8_mxfp4_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 149 行；_call→self.native.fp8_fp4_mega_moe@147。参考位置 reference.py:153。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="fp8-scaled-fused-moe"></a>

## fp8_scaled_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 853 行；_build@905。参考位置 reference.py:52。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="mxfp8-fused-moe"></a>

## mxfp8_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 149 行；_call→self.native.fp8_fp4_mega_moe@147。参考位置 reference.py:143。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="nvfp4-fused-moe"></a>

## nvfp4_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 1023 行；self._fast.get@1101。参考位置 reference.py:96。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

编辑原证索引。[r11_a_operator_paths.tsv](../../../r11_a_operator_paths.tsv) · [r11_a_operators.tsv](../../../r11_a_operators.tsv) · [r12_b_contracts.tsv](../../../r12_b_contracts.tsv) · [r11_b_private_contracts.tsv](../../../r11_b_private_contracts.tsv)
