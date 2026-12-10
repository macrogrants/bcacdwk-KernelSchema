# SM90 · 算法实参和分发对象

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-8f7197e986f2349"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls.SharedStorageDKDV`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L287)

<a id="operand-fe16f6566e7ffdc"></a> `FFPAAttnBwdDKDVSm90SplitD._get_shared_storage_cls.SharedStorageDKDV`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L291)

<a id="operand-ccf89dff942e97a"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, c] * softmax_scale_log2 - lse_val, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1208)

<a id="operand-53297f0520866ba"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1225)

<a id="operand-7942a6faf241482"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1509)

<a id="operand-e17124171414f29"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1687)

<a id="operand-9b7d4828d5c99f4"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1701)

<a id="operand-47c7aff0517f038"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1618)

<a id="operand-3e0d32b4de19250"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1626)

<a id="operand-77c0539a24a4820"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L611)

<a id="operand-02209a0203ad0e0"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L617)

<a id="operand-586ddde9dc63cb4"></a> `FFPAAttnBwdDKDVSm90SplitD.load`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L847)

<a id="operand-70ebc94254e7fe8"></a> `FFPAAttnBwdDKDVSm90SplitD.zero_v_tail_smem_wg2`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1565)

<a id="operand-c70b9b044f29254"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls.SharedStorageDKDV`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L382)

<a id="operand-a927ee08ba2f923"></a> `FFPAAttnBwdDKDVSm90SplitDD384._get_shared_storage_cls.SharedStorageDKDV`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L386)

<a id="operand-b30585be6faa260"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, c] * softmax_scale_log2 - lse_val, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1645)

<a id="operand-2524e0e18d28090"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1661)

<a id="operand-0e9ebd83ea2365f"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2026)

<a id="operand-0da859e5a7f4192"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2211)

<a id="operand-a44faadf1f4c52e"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2222)

<a id="operand-a50ea6b4d139992"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2335)

<a id="operand-780905e1d605c1d"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2346)

<a id="operand-8f4df5983293bcf"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2148)

<a id="operand-2971eb08c467c58"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2155)

<a id="operand-067bd3982daf679"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2273)

<a id="operand-f7de252176325c2"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2280)

<a id="operand-3e2b987e9aca6d3"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L816)

<a id="operand-2751538939758a6"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L822)

<a id="operand-e17092dd156e120"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1138)

<a id="operand-a4528e259325353"></a> `FFPAAttnBwdDKDVSm90SplitDD384.zero_v_tail_smem_wg2`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2101)

<a id="operand-6c35bac347f8738"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls.SharedStorageDQ`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L298)

<a id="operand-4afffbff5e19e1e"></a> `FFPAAttnBwdDQSm90SplitD._get_shared_storage_cls.SharedStorageDQ`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L302)

<a id="operand-8f6b7ebcb427846"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, c] * softmax_scale_log2 - lse_val, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1259)

<a id="operand-e4cba832c1c591f"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1269)

<a id="operand-4ed4e7ae8cbe8b5"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1635)

<a id="operand-1401f73fd796e8e"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1785)

<a id="operand-e60dfe750caa303"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1813)

<a id="operand-e46123fe4218169"></a> `FFPAAttnBwdDQSm90SplitD.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L619)

<a id="operand-778a4d354d9baab"></a> `FFPAAttnBwdDQSm90SplitD.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L625)

<a id="operand-881211b9200a216"></a> `FFPAAttnBwdDQSm90SplitD.load`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L810)

<a id="operand-264c5c3cecb30bd"></a> `FFPAAttnBwdDQSm90SplitD.zero_kv_tail_smem_wg2`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1728)

<a id="operand-1ed5c6523f5fb10"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls.SharedStorageDQ`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L340)

<a id="operand-516a5ff9d95ced3"></a> `FFPAAttnBwdDQSm90SplitDD384._get_shared_storage_cls.SharedStorageDQ`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L344)

<a id="operand-44b01da58a47a08"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, c] * softmax_scale_log2 - lse_val, fastmath=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1465)

<a id="operand-8ebfa1e9733ef22"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1475)

<a id="operand-189d7a6996d93e7"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1879)

<a id="operand-ae8b2ecbc41d90d"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2018)

<a id="operand-10f4e039af39141"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2039)

<a id="operand-4301b67b9b37e74"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L2074)

<a id="operand-c07a4d00c83be35"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L721)

<a id="operand-074e46b0774ad18"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L727)

<a id="operand-7c5ced02cba0d9f"></a> `FFPAAttnBwdDQSm90SplitDD384.load`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L944)

<a id="operand-0181be039f1566b"></a> `FFPAAttnBwdDQSm90SplitDD384.zero_kv_tail_smem_wg2`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1962)

<a id="operand-767ec01fe004a81"></a> `FFPAAttnFwdSm90SplitD._mma_wg1_one_n_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1465)

<a id="operand-18ec4eaa4beae5c"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1827)

<a id="operand-171b1532caccf80"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1833)

<a id="operand-84f798e3d200039"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1304)

<a id="operand-f5eeb0af6862695"></a> `FlashAttentionBackwardSm90._get_shared_storage_cls`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L315)

<a id="operand-6ddee6d96b88f14"></a> `FlashAttentionBackwardSm90._get_shared_storage_cls`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L318)

<a id="operand-df90a66b1e2f992"></a> `FlashAttentionBackwardSm90._get_shared_storage_cls`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L314)

<a id="operand-befdc783af80f87"></a> `FlashAttentionBackwardSm90._get_shared_storage_cls`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L317)

<a id="operand-a0f8893148bf51b"></a> `FlashAttentionBackwardSm90._get_stat`。按 layout 将偏移解释成相应的逻辑坐标。实参 `row, (vecsize, 8, cute.shape(tSrS, mode=[0, 1]))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1457)

<a id="operand-d80800daf7e0575"></a> `FlashAttentionBackwardSm90._get_stat`。按 layout 将偏移解释成相应的逻辑坐标。实参 `row, (vecsize, 8, cute.shape(tSrS, mode=[0, 1]))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1438)

<a id="operand-5c04d9c5b249cdf"></a> `FlashAttentionBackwardSm90._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L242)

<a id="operand-8000797ccb6ad82"></a> `FlashAttentionBackwardSm90._setup_attributes`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L241)

<a id="operand-a6bd6c491c11d2d"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwd.Epilogue), num_threads=self.num_mma_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1643)

<a id="operand-1c94801de37dfcb"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1682)

<a id="operand-878fa1ed7bc38de"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1690)

<a id="operand-017ad67ae3813b6"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1723)

<a id="operand-7548df5a3b22e51"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1738)

<a id="operand-ab47df788844fe6"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1757)

<a id="operand-462da0122a825d0"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwd.Epilogue), num_threads=self.num_mma_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1622)

<a id="operand-35241f52cf1baff"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1663)

<a id="operand-d3f99b164b527fc"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1671)

<a id="operand-fb05a60d4b1e0ca"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1697)

<a id="operand-8621791bc98b74f"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1709)

<a id="operand-1be10012df1f10c"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1725)

<a id="operand-0d0313a7696adb4"></a> `FlashAttentionBackwardSm90.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L714)

<a id="operand-e1572e95956e1c3"></a> `FlashAttentionBackwardSm90.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L720)

<a id="operand-63a9d3f893bfc80"></a> `FlashAttentionBackwardSm90.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L701)

<a id="operand-f0844af70a7281e"></a> `FlashAttentionBackwardSm90.kernel`。向上对齐到给定粒度后再分配或切块。实参 `self.tile_m, 64`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L707)

<a id="operand-597e62118e13a6f"></a> `FlashAttentionBackwardSm90.load`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L958)

<a id="operand-0fdaa3a581a5302"></a> `FlashAttentionBackwardSm90.load`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L943)

<a id="operand-32f87cad9d4d32b"></a> `FlashAttentionBackwardSm90.mma`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwd.PdS), num_threads=self.num_mma_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1257)

<a id="operand-18c95d50e6f8d50"></a> `FlashAttentionBackwardSm90.mma`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierBwd.PdS), num_threads=self.num_mma_threads`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1242)

<a id="operand-b436f771a5ecb63"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, c] * softmax_scale_log2 - lse_val, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1520)

<a id="operand-194ef28723b2ed5"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1555)

<a id="operand-474ed26d2fd387f"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1570)

<a id="operand-d167f19f78591d1"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1596)

<a id="operand-009bad19c2ca516"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `acc_S_mn[r, c] * softmax_scale_log2 - lse_val, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1501)

<a id="operand-c4e7c2767177d63"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1536)

<a id="operand-1fac8754c241c6d"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1551)

<a id="operand-6c70e1d6e704392"></a> `FlashAttentionBackwardSm90.mma_one_m_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1577)

<a id="operand-16b3a62bc6e8fac"></a> `FlashAttentionForwardSm90.first_half_block_overlap`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L1304)

<a id="operand-a01b250a629d14a"></a> `FlashAttentionForwardSm90.first_half_block_overlap`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1315)

<a id="operand-7cefa6382a82f95"></a> `FlashAttentionForwardSm90.mma_one_n_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L1389)

<a id="operand-f2e94c8609b797e"></a> `FlashAttentionForwardSm90.mma_one_n_block`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1400)

<a id="operand-ea92870f706fd0b"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L1464)

<a id="operand-e06fbc8e5d1fdce"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1475)

<a id="operand-61e256cd270dbbe"></a> `GemmSm90.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=int(NamedBarrierGemm.Epilogue), num_threads=self.num_epi_warps * cute.arch.WARP_SIZE`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L221)

<a id="operand-77eba9fbad29ee4"></a> `GemmSm90.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L659)

<a id="operand-5d1145b901f9a73"></a> `GemmSm90.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L661)

<a id="operand-525bc4c61e40d67"></a> `GemmSm90.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L675)

<a id="operand-d30de9b8ad6cab6"></a> `GemmSm90.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L949)

<a id="operand-d5b8e580f5ab959"></a> `_compile_bwd_preprocess`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L101)

<a id="operand-1a868c321e270fc"></a> `_ffpa_attn_backward_sm90`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_bwd_sm90.py#L294)

<a id="operand-2e4879c9a1f3bfe"></a> `_ffpa_attn_forward_sm90`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm90.py#L142)

<a id="operand-5016b38e6f4d387"></a> `_ffpa_attn_forward_sm90`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。实参 `*compile_args, options="--enable-tvm-ffi --ptxas-options '--verbose --warn-on-spills --warn-on-local-memory-usage'"`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_ffpa_fwd_sm90.py#L274)

[返回SM90 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-7d38859d0)
