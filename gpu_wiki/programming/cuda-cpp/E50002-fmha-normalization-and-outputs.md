# E50002　BF16/FP16 与逐 token/head FP8 FMHA 的可见输出

BF16/FP16 的 paged FMHA 由页表、实际 KV 长度和 `cu_seqlens_q` 确定有效位置，按 Q/KV head 映射、causal 与窗口计算 logits，并用自然指数做稳定归一化。若提供逐 head `sink`，将其 `exp` 加入分母（sink 无对应 V）。自然 `logsumexp` 除以 `ln 2` 得到 `log2 LSE`；要求传入可写 `out`。`(lse, return_lse)` 的四种组合：提供 `lse` 缓冲即写入，不提供则不写；`return_lse=True` 返回 `(out, lse)`（无缓冲时为 `(out, None)`），`False` 只返回 `out`。

适用条件为 CUDA C++，历史 SM103 合同与 CPU 人工参考；分页、causal、KV scale，逐项区别。

[检验 sink、缓冲区与返回](../../examples/operators/fmha_contract.py)

<a id="contract"></a>

## 输入和验证

- **BF16/FP16 入口：** 取 1 条 query、1 个 head、2 个可见零分数 key、`V=(2, 6)`、`scale=1`。无 sink 时两种 dtype 输出均为 4，FP32 `LSE=1`；加 1 个零分数 sink 后分母为 3，BF16 `out=2.671875`、FP16 `out=2.666015625`，FP32 `LSE=1.5849624872207642`。两条入口的默认容差均为 `atol=0.01`、`rtol=0.05`，允许不匹配比例 0。
- **逐 token/head FP8 KV 入口：** 输入归一化时固定 `causal=True`、`window_left=−1`、`sinks=None`、`lse=None`（公开签名虽带 `causal`、`window_size`、`sinks`，该参考路径会忽略它们；公共 helper 的 LSE 换底分支也不可达）。Q/out 为 BF16，K/V payload 为 E4M3，K/V 各按 token 与 KV head 取 scale，Q 的尺度为 1。每组至多 32 个 key，FP32 QK 乘 softmax scale 和 K scale；按组内稳定最大值累加未舍入的 `exp` 分母，再将「未归一权重 × V scale」先舍入到 BF16 后与 V payload 做 PV（最大值更新时同步修正已累加的分子分母）。仅原位写 `out` 并返回 `None`，不对外提供 LSE。上述零分数、单位 scale 输入同样得 `out=4`。默认容差为逐点 `atol=0.01`、`rtol=0.05`，允许不匹配比例 `0.001` 且相对 L2 `≤0.01`。

<a id="fp8-visible-output"></a>

## 区别三条调用的观察对象

- **BF16/FP16 缓冲与返回：** 调用前先向 `out` 和可选 `lse` 填 NaN，分别切换 `return_lse` 并核对缓冲是否被改写以及 Python 返回对象（是否提供缓冲决定是否写 LSE，`return_lse` 决定返回单对象或二元组）。
- **逐 token/head FP8 数值消融：** 只提供 `out`，改第二个 token 的 V scale 只应改变其 PV 贡献、不改归一化分母——仅把第二个 V scale 由 1 改为 2 时，BF16 `out` 由 4 变为 7。另将两把 key 分数改为 `(0, −0.5)`、单位 scale 时，正确 `out=3.5`（第二权重 `0.60653067` 进分母、`0.60546875` 进 PV）；提前舍入分母或延迟 PV 舍入都会错成 `3.515625`。逐 head 改变 scale 还可检出错误广播。[在主机复算](../../examples/operators/README.md)

## 相关条目

[paged KV、latent cache 和有效 token](E50003-paged-kv-and-latent-cache.md) · [attention 后端选择和 split-KV 合并](E50008-attention-backends-and-split-kv.md) · [L20D 多 launch 的五窗中位](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md)
