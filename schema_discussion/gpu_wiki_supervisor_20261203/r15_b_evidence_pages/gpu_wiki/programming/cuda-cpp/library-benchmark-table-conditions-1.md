# 原库实现的形状与整核测窗（1）

这些原行分别属于库的支持声明、布局/配置或作者实验。识别完整表头和目标后再使用；相对排名不提供独立性能归因。

<a id="data-adef54cc98003c"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `97.10 / 497.01 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L123)

<a id="data-4c97f617047d96"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `97.10 / 497.01 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L123)

<a id="data-5ea58c7ff632e3"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `98.89 / 496.05 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L122)

<a id="data-1bbbc533cb69ac"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `98.89 / 496.05 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L122)

<a id="data-0110c09a4c07e4"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `13.87 / 56.95 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L119)

<a id="data-f8fad70ccdf387"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `13.87 / 56.95 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L119)

<a id="data-cddf8919c0dcfd"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `13.92 / 56.94 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L118)

<a id="data-886d2bb1f05dcf"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `13.92 / 56.94 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L118)

<a id="data-084d59417a9b6e"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `183.01 / 934.03 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L121)

<a id="data-5f805d4275960d"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `183.01 / 934.03 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L121)

<a id="data-44e1f1d03e0944"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `184.66 / 933.70 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L120)

<a id="data-70236e495c4083"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `184.66 / 933.70 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L120)

<a id="data-1221d519ec6f58"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `45.80 / 253.24 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L125)

<a id="data-8406464f504772"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `45.80 / 253.24 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L125)

<a id="data-1a84c84f91c353"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `46.30 / 252.40 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L124)

<a id="data-ad40d5f39ecdf6"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `46.30 / 252.40 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L124)

<a id="data-05a440ca1a4613"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `187.01 / 933.86 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L117)

<a id="data-f609cd40063460"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `187.01 / 933.86 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L117)

<a id="data-b954a8817b4ea7"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `188.43 / 937.25 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L116)

<a id="data-d264d9d2e145a4"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `188.43 / 937.25 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L116)

<a id="data-2eea0186756ae6"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `25.38 / 130.72 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L93)

<a id="data-132368978f5522"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `25.38 / 130.72 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L93)

<a id="data-1c48c7429689b3"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `25.84 / 130.43 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L92)

<a id="data-58e6562f6adcbb"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `25.84 / 130.43 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L92)

<a id="data-9f383cb13ee164"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `7.11 / 29.49 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L89)

<a id="data-81538c54a1f6a7"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `7.11 / 29.49 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L89)

<a id="data-ac230f30e66a86"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `7.13 / 29.59 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L88)

<a id="data-af8189f1b6a564"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `7.13 / 29.59 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L88)

<a id="data-73137c5fd98c34"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `46.16 / 239.07 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L91)

<a id="data-edb6cf0b834a25"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `46.16 / 239.07 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L91)

<a id="data-8ed8addf3ad6ea"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `46.38 / 239.77 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L90)

<a id="data-da5f347426594a"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `46.38 / 239.77 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L90)

<a id="data-3916d284abd0b6"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `11.81 / 70.83 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L95)

<a id="data-f733cf920c2b45"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `11.81 / 70.83 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L95)

<a id="data-939cacf98b30e8"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `11.88 / 71.09 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L94)

<a id="data-5bdfed01ccaaad"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `11.88 / 71.09 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L94)

<a id="data-c50441e46c0187"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `48.38 / 239.17 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L87)

<a id="data-ff40a9223832df"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `48.38 / 239.17 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L87)

<a id="data-5d1a782aae0e16"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `48.67 / 239.57 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L86)

<a id="data-efc270692fe5be"></a> `Backward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `48.67 / 239.57 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L86)

<a id="data-52eda8573cf7fc"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `23.09 / 74.20 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L108)

<a id="data-b916fbf6d2561c"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `23.09 / 74.20 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L108)

<a id="data-c049cc22324f82"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `23.89 / 74.92 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L107)

<a id="data-97867b5aebf18f"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `23.89 / 74.92 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L107)

<a id="data-ce25999064af8c"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `4.16 / 8.64 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L104)

<a id="data-5ebdfed6a0aca0"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `4.16 / 8.64 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L104)

<a id="data-eeb06f42eebc58"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `4.06 / 8.72 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L103)

<a id="data-59dcc3358cbd24"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/16384。作者整核 FFPA/SDPA 的成对时间为 `4.06 / 8.72 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L103)

<a id="data-5bd150b357e548"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `41.31 / 142.98 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L106)

<a id="data-eabd8b8d67770d"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `41.31 / 142.98 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L106)

<a id="data-76c02106f2561e"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `42.17 / 144.28 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L105)

<a id="data-b4bd5ec2377635"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `42.17 / 144.28 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L105)

<a id="data-8f934786768830"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `10.90 / 33.67 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L110)

<a id="data-27de6fe30b572a"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `10.90 / 33.67 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L110)

<a id="data-1d40c911baed8d"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `11.16 / 34.46 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L109)

<a id="data-a08c63be686fbb"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=16383/16383。作者整核 FFPA/SDPA 的成对时间为 `11.16 / 34.46 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L109)

<a id="data-97bbcc79e3953c"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `42.28 / 143.35 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L102)

<a id="data-5ccc912c669c48"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=bf16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `42.28 / 143.35 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L102)

<a id="data-908141bdc90a42"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `43.11 / 144.70 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L101)

<a id="data-4e61b2065e5117"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 16K, D=512)`，Case=self-attn，dtype=fp16，Nq/Nkv=16384/16384。作者整核 FFPA/SDPA 的成对时间为 `43.11 / 144.70 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L101)

<a id="data-06a088d5ec9116"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `6.34 / 16.76 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L78)

<a id="data-e22ab28716146d"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `6.34 / 16.76 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L78)

<a id="data-6f570a9b26d8e0"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `6.54 / 16.99 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L77)

<a id="data-7b5a65c22e4f7c"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=causal，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `6.54 / 16.99 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L77)

<a id="data-1fc40bea7791d7"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `2.22 / 4.03 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L74)

<a id="data-07cd42d84a0cd7"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=bf16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `2.22 / 4.03 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L74)

<a id="data-cd246aa8a8bfba"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `2.25 / 4.07 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L73)

<a id="data-764980d68f99fb"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=cross-attn，dtype=fp16，Nq/Nkv=1024/8192。作者整核 FFPA/SDPA 的成对时间为 `2.25 / 4.07 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L73)

<a id="data-0007d892d7d52f"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `10.92 / 32.52 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L76)

<a id="data-48ccc0701ebbe8"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=bf16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `10.92 / 32.52 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L76)

<a id="data-74ac420681932b"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `11.46 / 33.36 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L75)

<a id="data-0b3702ee2d7e88"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=gqa，dtype=fp16，Nq/Nkv=8192/8192。作者整核 FFPA/SDPA 的成对时间为 `11.46 / 33.36 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L75)

<a id="data-71e93d24aefb97"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `3.06 / 7.93 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L80)

<a id="data-9c27150cef80fb"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=bf16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `3.06 / 7.93 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/docs/bench/README.md#L80)

<a id="data-289c73c2d72e3e"></a> `Forward Pass (CuTeDSL, NVIDIA H200, 8K, D=512)`，Case=non-aligned，dtype=fp16，Nq/Nkv=8191/8191。作者整核 FFPA/SDPA 的成对时间为 `3.05 / 8.05 ms`；该时间须随本实现与形状解释，无法定位单一硬件指令。 [定版表行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/bench/README.md#L79)

[返回原库实现的形状与整核测窗（1）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
