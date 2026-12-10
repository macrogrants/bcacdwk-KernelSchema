# SM80 · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-f1c29d63a57d3f"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`。该输入/中间配置 `stage_do` 从 `d_block % ns_dO` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L620)

<a id="body-9af2ddf9328518"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`。该输入/中间配置 `stage_do` 从 `score_d_block % ns_dO` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L480)

<a id="body-683c3697b36de9"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`。该输入/中间配置 `stage_q` 从 `d_block % ns_Q` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L619)

<a id="body-ae13fd1fc75af8"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`。该输入/中间配置 `stage_q` 从 `score_d_block % ns_Q` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L479)

<a id="body-d107100e2ae7bf"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`。该输入/中间配置 `stage_do` 从 `score_d_block % ns_dO` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L471)

<a id="body-e7c20128aee524"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`。该输入/中间配置 `stage_q` 从 `d_block % ns_Q` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L549)

<a id="body-532fd52084b37d"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`。该输入/中间配置 `stage_q` 从 `score_d_block % ns_Q` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L403)

<a id="body-62ee1a6962f687"></a> `GemmSm80.__init__`。该输入/中间配置 `ab_bytes_per_stage` 从 `(tile_m + tile_n) * tile_k * a_dtype.width // 8` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L93)

<a id="body-888d5df1b3ef4a"></a> `GemmSm80.__init__`。该输入/中间配置 `self.ab_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L106)

<a id="body-4c7314ba99d062"></a> `GemmSm80.__init__`。该输入/中间配置 `self.epi_c_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L108)

<a id="body-768cbe7000db46"></a> `GemmSm80.__init__`。该输入/中间配置 `self.epi_stage` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm80.py#L107)

[返回SM80 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)
