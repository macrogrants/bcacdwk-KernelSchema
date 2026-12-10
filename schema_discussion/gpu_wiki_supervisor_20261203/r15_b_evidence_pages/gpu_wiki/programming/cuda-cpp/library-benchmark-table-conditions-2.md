# 原库实现的形状与整核测窗（2）

这些原行分别属于库的支持声明、布局/配置或作者实验。识别完整表头和目标后再使用；相对排名不提供独立性能归因。

<a id="data-c920a48fdebc3b"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `3.05 / 8.05 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L79)

<a id="data-954759ca17fb14"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `11.82 / 32.47 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L72)

<a id="data-cc57a5d05d0f57"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `11.82 / 32.47 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L72)

<a id="data-cfe9dfda226aaf"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `11.42 / 33.10 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L71)

<a id="data-af21192dfa4869"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `11.42 / 33.10 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L71)

[返回原库实现的形状与整核测窗（2）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
