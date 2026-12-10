# 四题包的 CuTe DSL 入口和验收层次

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="fa4-prefill"></a>

## fa4_prefill

完整 causal prefill：按页表和行的 query 起点构造因果 mask；按头 softmax 后乘 V。HND 与 query/KV 头整除是本题门禁。 调用定位到 solution.py 第 38 行；cum_seq_lens_q.numel@75。参考位置 fa4_prefill/reference.py:11。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

<a id="fa4-decode"></a>

## fa4_decode

页式 causal decode 依 seq_lens 和 head 映射限定可见 KV，使用原 bmm1/bmm2 scale；NCU production adapter 与归档 seed 路径独立。 调用定位到 solution.py 第 10 行；qoder_greenfield_decode_attention.run@26。参考位置 fa4_decode/reference.py:11。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

<a id="qsa-prefill"></a>

## qsa_prefill

按稀疏索引读取候选 KV，先屏蔽无效项再 softmax；验收是 BF16 FIT v3 的 eager 版本。graph replay 另需处理 ticket/tbase 生命周期。 调用定位到 solution.py 第 5 行；qwen38_core_qsa_cutedsl.operator.run@7。参考位置 qsa_prefill/reference.py:10。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

<a id="gdn-prefill"></a>

## gdn_prefill

M64 kernel 在完整 64-token 块数为奇数时仍可能需要中性 padding；旧修复把 static_tma_full_chunks 的判据限定 T 可被 128 整除，以保持 final_state。 调用定位到 solution.py 第 812 行；torch.inference_mode@811。参考位置 gdn_prefill/reference.py:274。2133621f 固定四题包，baseline、selected、production 各有自己的入口按「按四题包自己的 validation/production 区分」回读原件。

编辑原证索引。[r11_a_operator_paths.tsv](../../../r11_a_operator_paths.tsv) · [r11_a_operators.tsv](../../../r11_a_operators.tsv) · [r12_b_contracts.tsv](../../../r12_b_contracts.tsv) · [r11_b_private_contracts.tsv](../../../r11_b_private_contracts.tsv)
