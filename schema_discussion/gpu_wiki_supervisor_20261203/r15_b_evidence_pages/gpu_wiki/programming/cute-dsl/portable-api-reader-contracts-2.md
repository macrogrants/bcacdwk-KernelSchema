# PORTABLE · 读具名调用的输入（2）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-68cc14ddf0147d"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `row_scale`。 [softmax.py 第 174 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L174)

<a id="read-dc3446ac6128ba"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `row_scale`。 [softmax.py 第 248 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L248)

<a id="read-ee69ac51b7380c"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `row_scale`。 [softmax.py 第 164 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L164)

<a id="read-a5f39f99f2da30"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `sink_val`。 [softmax.py 第 198 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L198)

<a id="read-ce3a25accd6c0c"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `sink_val`。 [softmax.py 第 133 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L133)

<a id="read-222ccb821d6612"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `sink_val`。 [softmax.py 第 124 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L124)

<a id="read-59e0f8b7c89827"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `t.shape`。 [layout_utils.py 第 43 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L43)

<a id="read-47e37bb601d594"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `t.shape`。 [layout_utils.py 第 85 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L85)

<a id="read-1b54a224855dff"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `t.shape`。 [layout_utils.py 第 128 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L128)

<a id="read-0ee018041f8234"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `tAcc.shape, mode=[0]`。 [tensor_spec.py 第 638 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L638)

<a id="read-459006981b0302"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `tCrC_f32_mn, mode=[0]`。 [broadcast_utils.py 第 20 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L20)

<a id="read-63b8f24885a8d7"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `tCrC_f32_mn, mode=[1]`。 [broadcast_utils.py 第 24 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L24)

<a id="read-2c6493f4b0c284"></a> `cute.size`。对 CuTe tensor 或 layout 的所选层级求逻辑大小；padding/零 stride 会让它与实际所需存储不同。实际传入 `tv_layout, mode=[0]`。 [reduction_base.py 第 53 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L53)

<a id="read-d2e8855af43fb4"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, cute.size(acc_S_row.shape), 2, unroll_full=True`。 [softmax.py 第 340 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L340)

<a id="read-e09aaf654e2917"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, cute.size(acc_S_row.shape), 2, unroll_full=True`。 [softmax.py 第 230 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L230)

<a id="read-6e774664fb6692"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, n_vals, vec_size, unroll_full=True`。 [softmax.py 第 516 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L516)

<a id="read-bdc730411c6512"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, n_vals, vec_size, unroll_full=True`。 [softmax.py 第 639 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L639)

<a id="read-4fe5c29b3d5b2f"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, n_vals, vec_size, unroll_full=True`。 [softmax.py 第 327 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L327)

<a id="read-1872b288f8df7a"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, n_vals, vec_size, unroll_full=True`。 [softmax.py 第 462 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L462)

<a id="read-023c505dccb819"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, n_vals, vec_size, unroll_full=True`。 [softmax.py 第 405 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L405)

<a id="read-e50acb1fba5984"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `0, n_vals, vec_size, unroll_full=True`。 [softmax.py 第 530 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L530)

<a id="read-7536e16573e609"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `1, n // k, unroll_full=True`。 [bitonic_sort.py 第 114 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L114)

<a id="read-ce443d40bb8ac4"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `2, unroll_full=True`。 [layout_utils.py 第 101 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L101)

<a id="read-39d54102f46922"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `2, unroll_full=True`。 [layout_utils.py 第 146 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L146)

<a id="read-ebdce089065691"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 826 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L826)

<a id="read-a54dbc7e6a0b48"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 891 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L891)

<a id="read-feeeb5b4827598"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 909 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L909)

<a id="read-91689e55f3f92d"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 934 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L934)

<a id="read-8d6a59a28d5cc5"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 579 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L579)

<a id="read-7675e21a8fb500"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 643 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L643)

<a id="read-526f3c13e0aa34"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 661 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L661)

<a id="read-670aab11d373eb"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(acc_S.shape), unroll_full=True`。 [mask.py 第 686 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L686)

<a id="read-c8f211a2133b3f"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_max), unroll_full=True`。 [softmax.py 第 150 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L150)

<a id="read-57b7e749be8a79"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_max), unroll_full=True`。 [softmax.py 第 80 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L80)

<a id="read-152720578aae8d"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_max), unroll_full=True`。 [softmax.py 第 76 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L76)

<a id="read-8264e920f69fe5"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_scale), unroll_full=True`。 [softmax.py 第 239 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L239)

<a id="read-84a92b2b6eb1e1"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_scale), unroll_full=True`。 [softmax.py 第 175 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L175)

<a id="read-4e54134db86428"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_scale), unroll_full=True`。 [softmax.py 第 214 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L214)

<a id="read-1fa571de9fd2ff"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_scale), unroll_full=True`。 [softmax.py 第 249 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L249)

<a id="read-9631189f3eda6c"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_scale), unroll_full=True`。 [softmax.py 第 165 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L165)

<a id="read-dba4f470f10f47"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_sum), unroll_full=True`。 [softmax.py 第 207 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L207)

<a id="read-2193021c5a0628"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_sum), unroll_full=True`。 [softmax.py 第 142 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L142)

<a id="read-06c8b13a8b6c0b"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(row_sum), unroll_full=True`。 [softmax.py 第 133 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L133)

<a id="read-717289015f52af"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(t.shape) // 4, unroll_full=True`。 [layout_utils.py 第 100 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L100)

<a id="read-025c8e154b6adf"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(t.shape) // 4, unroll_full=True`。 [layout_utils.py 第 144 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L144)

<a id="read-cbd9e3bd9eadd3"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tCrC_f32_mn, mode=[0]), unroll_full=True`。 [broadcast_utils.py 第 21 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L21)

<a id="read-50a2ca52aa3a07"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tCrC_f32_mn, mode=[1]), unroll_full=True`。 [broadcast_utils.py 第 25 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L25)

<a id="read-4e2f3933df18a0"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tDrColVec), unroll_full=True`。 [gemm_default_epi.py 第 86 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_default_epi.py#L86)

<a id="read-8bd21d2baaab93"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tDrColVec_mn, mode=[0]), unroll_full=True`。 [gemm_dact.py 第 152 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L152)

<a id="read-769a3147e88763"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tDrColVec_mn, mode=[0]), unroll_full=True`。 [gemm_dact.py 第 181 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L181)

<a id="read-48345f0db567be"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tDrColVec_mn, mode=[1]), unroll_full=True, vectorize=True`。 [gemm_dact.py 第 154 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L154)

<a id="read-306eaed7959635"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tDrColVec_mn, mode=[1]), unroll_full=True, vectorize=True`。 [gemm_dact.py 第 183 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L183)

<a id="read-18502b303adba7"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tDrRowVec), unroll_full=True`。 [gemm_default_epi.py 第 83 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_default_epi.py#L83)

<a id="read-5b74123eae86f7"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tRS_rAuxOut) // 2, unroll_full=True`。 [gemm_norm_act.py 第 82 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L82)

<a id="read-b6e841429a87e3"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tRS_rAuxOut), unroll_full=True, vectorize=vectorize`。 [gemm_dact.py 第 63 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L63)

<a id="read-a9903fd4b0cae4"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tRS_rAuxOut), unroll_full=True, vectorize=vectorize`。 [gemm_norm_act.py 第 141 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L141)

<a id="read-e1e422fa51cdcf"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tRS_rAuxOut), unroll_full=True`。 [gemm_norm_act.py 第 79 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L79)

<a id="read-266d9e1462421b"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tRS_rD), vectorize=vectorize`。 [gemm_dact.py 第 167 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L167)

<a id="read-120060ed051918"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 218 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L218)

<a id="read-46cf197d3d6b9a"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 305 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L305)

<a id="read-d70ae1f7fb4f45"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 343 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L343)

<a id="read-c82b36d17326ea"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 393 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L393)

<a id="read-7623dd9bc5cb6d"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 418 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L418)

<a id="read-fbe0df894775db"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 162 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L162)

<a id="read-99d58a47b7146a"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 248 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L248)

<a id="read-afe2f23d1cb24d"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 286 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L286)

<a id="read-79c0a258df1be6"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 336 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L336)

<a id="read-5e5f364c852d70"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 361 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L361)

<a id="read-fed02b34b7a0e1"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 174 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L174)

<a id="read-4c00cdf1a3b11d"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 260 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L260)

<a id="read-ef31fc33de12e2"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 297 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L297)

<a id="read-565c8362b0c0cc"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 346 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L346)

<a id="read-0e86d010d06bbf"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[0]), unroll_full=True`。 [mask.py 第 366 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L366)

<a id="read-b78057c4074cd1"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 216 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L216)

<a id="read-7ad2dc8a6a792a"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 318 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L318)

<a id="read-852b901b7bd79b"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 363 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L363)

<a id="read-2c1b6d54c2c666"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 384 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L384)

<a id="read-7a0c1195eae8ef"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 400 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L400)

<a id="read-20ef8ec6763fda"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 160 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L160)

<a id="read-420bc9491e4a4c"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 261 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L261)

<a id="read-d42d4862aaae73"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 306 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L306)

<a id="read-17166e5ee54ad1"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 327 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L327)

<a id="read-022ae130f9de35"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 343 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L343)

<a id="read-7b79846551de1e"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 172 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L172)

<a id="read-045e89355acd1c"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 273 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L273)

<a id="read-aa2ba208d3c983"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 316 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L316)

<a id="read-c3b8461d4d6a55"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 338 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L338)

<a id="read-fff1ecd91eee4e"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_mn.shape[1]), unroll_full=True`。 [mask.py 第 352 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L352)

<a id="read-08f9f253482055"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_t2r.shape), unroll_full=True`。 [mask.py 第 662 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L662)

<a id="read-718b6321e80aa5"></a> `cutlass.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `cute.size(tScS_t2r.shape), unroll_full=True`。 [mask.py 第 758 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L758)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
