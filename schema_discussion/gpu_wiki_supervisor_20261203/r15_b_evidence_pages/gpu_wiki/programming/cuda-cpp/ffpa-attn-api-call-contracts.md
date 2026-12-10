# ffpa-attn · 按真实参数检查库调用

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-cf05a7365b000"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_bf16f32`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `K`, `torch::kBFloat16`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L94)

<a id="api-97aea4c5e388b"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_bf16f32`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `Q`, `torch::kBFloat16`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L93)

<a id="api-1990c9f48ae77"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_bf16f32`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `V`, `torch::kBFloat16`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L95)

<a id="api-31d0c12e62454"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_fp16f16`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `K`, `torch::kHalf`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L20)

<a id="api-31160b35771dc"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_fp16f16`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `Q`, `torch::kHalf`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L19)

<a id="api-277cec772b253"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_fp16f16`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `V`, `torch::kHalf`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L21)

<a id="api-9df5d7d804636"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_fp16f32`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `K`, `torch::kHalf`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L57)

<a id="api-fa4ffae91f0b6"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_fp16f32`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `Q`, `torch::kHalf`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L56)

<a id="api-ed5d8e9faf69d"></a> **`CHECK_TORCH_TENSOR_DTYPE`**（`::ffpa_attn_fwd_fp16f32`）。在调用 kernel 前检查传入 tensor 的标量类型。实参 `V`, `torch::kHalf`。 [实际使用处](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_dispatch.cu#L58)

[返回ffpa-attn 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
