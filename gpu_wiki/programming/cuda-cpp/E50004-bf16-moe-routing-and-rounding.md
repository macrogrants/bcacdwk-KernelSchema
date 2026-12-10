# E50004　BF16 MoE 的分数、舍入与合并

把路由分数乘在 FC2 之前。x 与第一个 expert 权重展开到 FP32，FC1 点积后 BF16→FP32。按该入口的激活参数做 gated activation，乘该路 score，再 BF16→FP32。FC2 点积后第三次 BF16→FP32。同 token 的各路用 FP32 累加，最终转 y.dtype、原位写 y，返回 None。空 expert 的贡献为零，负路由 ID 不匹配有效 expert。一个 token 的所有路都无效时，原位写回的 y 行为零。

适用条件为 CUDA C++，历史 L20D 路由合同；人工有限 FP32/BF16 标量，SwiGLU 无截断。

[计算三处 BF16 舍入](../../examples/operators/moe_rounding.py)

<a id="contract"></a>

## 输入和验证

人工 SwiGLU 基线：`alpha=1`、`beta=0`、无 clamp；`x=(1, 1/128)`，gate 权重 `(1, 0.5)`，up 权重 `(1, 0)`，FC2 系数 `1.5`。在 `examples/operators` 运行 `python3 moe_rounding.py`，可用以下四组固定输入区分三处 BF16 舍入和路由乘积位置（较宽容差可能把它们全放过）：

- **单路 `score=0.3`：** 正确首元素为 `0.330078125`；把 `score` 挪到 FC2 之后会变成 `0.328125`，省略 FC1 后舍入则变成 `0.33203125`。
- **双路 `(0.3, 0.7)`（两个相同 expert）：** 两路 FC2 贡献 `0.330078125` 与 `0.765625` 先在 FP32 累加再转 BF16，得 `1.09375`。
- **双路 `(0.05, 0.30)`：** 正确 `y=0.384765625`；单独省去加权激活后的 BF16 舍入会变成 `0.3828125`。
- **双路 `(0.05, 0.35)`：** 正确 `y=0.4375`；直接合并未舍入的 FC2 输出会变成 `0.439453125`。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50004-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[低精度 MoE 的 expert 寻址和量化写回](E50005-quantized-moe-expert-dispatch.md) · [比较器、原位输出和浮点容差](E50022-numeric-oracles-and-observable-outputs.md)
