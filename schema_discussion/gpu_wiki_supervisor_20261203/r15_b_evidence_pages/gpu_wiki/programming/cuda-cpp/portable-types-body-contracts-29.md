# PORTABLE · 类型如何绑定到实现（29）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-97c83825c40085"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 128, 8, 2, 4, 4, true, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L219)

<a id="body-cfbd07963c3e47"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 128, 8, 2, 4, 4, true, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L225)

<a id="body-ba87ca9aa8c95b"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 32, 8, 4, 1, 2, true, true, T>, false, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L302)

<a id="body-bb7f8e5d195552"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 64, 8, 4, 2, 2, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L277)

<a id="body-ca95818caefd32"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 64, 8, 4, 2, 2, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L297)

<a id="body-5441d2c7baf7fd"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 64, 8, 4, 2, 2, false, true, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L299)

<a id="body-aac9bc636d00a7"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 64, 8, 4, 2, 2, true, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L256)

<a id="body-de3bba510af78c"></a> `FLASH_NAMESPACE`。在 `run_flash_bwd` 实例中显式绑定 `Flash_bwd_kernel_traits<Headdim, 64, 64, 8, 4, 2, 2, true, true, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L279)

<a id="body-57b9b2a6ed849b"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 128, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L189)

<a id="body-e90de8bad4417a"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 128, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L201)

<a id="body-1f1b0dee4c26a9"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 128, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L176)

<a id="body-2e84a978509fbd"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 128, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L188)

<a id="body-2774a3265d04ad"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 32, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L248)

<a id="body-69e6269eb93d8f"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 32, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L264)

<a id="body-8e3872231c51e0"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 32, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L235)

<a id="body-38825dd3d9562e"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 32, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L251)

<a id="body-62ba9d3398572d"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L205)

<a id="body-ac949df717d8a1"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L222)

<a id="body-e689a571e81223"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L227)

<a id="body-ca59bd0ad54e64"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L253)

<a id="body-9aa317ba0fc652"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L192)

<a id="body-8b56ba2d1cb65a"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L209)

<a id="body-cafd27ddea1c19"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L214)

<a id="body-af75ccd9a3d0c3"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L240)

<a id="body-af9fbad54d16ed"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 8, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L277)

<a id="body-ce4a59672f3853"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 8, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L307)

<a id="body-51da5720fd9653"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 8, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L264)

<a id="body-eccaa65dd30bbb"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 128, 64, 8, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L294)

<a id="body-081596347323b7"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L224)

<a id="body-ee922a36906599"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L250)

<a id="body-08b2bb561a2d31"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L279)

<a id="body-46f3fcf711dd9c"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L309)

<a id="body-d272cfa6779e1e"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L211)

<a id="body-647f79fe2ff0c5"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L237)

<a id="body-da8ff3435853bb"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L266)

<a id="body-51b6d261ec6f4c"></a> `FLASH_NAMESPACE`。在 `run_flash_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, 64, 64, 4, false, false, T>, Is_dropout, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L296)

<a id="body-0c4a9f5efca93f"></a> `FLASH_NAMESPACE`。在 `run_flash_splitkv_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, kBlockM, kBlockN, 4, false, false, T>, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L182)

<a id="body-fa77ee9b286214"></a> `FLASH_NAMESPACE`。在 `run_flash_splitkv_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, kBlockM, kBlockN, 4, false, false, T>, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L169)

<a id="body-6d7ca2bd47a089"></a> `FLASH_NAMESPACE`。在 `run_flash_splitkv_fwd` 实例中显式绑定 `Flash_fwd_kernel_traits<Headdim, kBlockM, kBlockN_standard, 4, false, false, T>, Is_causal`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L178)

<a id="body-2efe3a5f2c68d6"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_` 实例中显式绑定 `elem_type, kHeadDim, Is_causal`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L761)

<a id="body-82507303fd195e"></a> `FLASH_NAMESPACE`。在 `run_mha_bwd_` 实例中显式绑定 `elem_type, kHeadDim, Is_causal`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L764)

<a id="body-af6600665a095b"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `elem_type, kHeadDim, Is_causal`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L248)

<a id="body-b275382ae957fd"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_` 实例中显式绑定 `elem_type, kHeadDim, Is_causal`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L248)

<a id="body-2405815af4ca8d"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `elem_type, kHeadDim, Is_causal`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L250)

<a id="body-49ea04fbd51a2c"></a> `FLASH_NAMESPACE`。在 `run_mha_fwd_splitkv_dispatch` 实例中显式绑定 `elem_type, kHeadDim, Is_causal`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L250)

<a id="body-b3c870eed4cba2"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_result_type` 在编译时由 `result_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L86)

<a id="body-5c8739332bd4c8"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_result_type` 在编译时由 `result_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L169)

<a id="body-cac30a9dd53b42"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_result_type` 在编译时由 `result_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L279)

<a id="body-addf37b1456dc2"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_result_type` 在编译时由 `result_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L372)

<a id="body-68e9adf2ee67fe"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_source_type` 在编译时由 `source_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L87)

<a id="body-98f546d34f963b"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_source_type` 在编译时由 `source_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L170)

<a id="body-f1a8cbfb7ad361"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_source_type` 在编译时由 `source_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L280)

<a id="body-f8c97b2ca29c4d"></a> `FastInterleavedAndBiasedNumericArrayConverter`。`scalar_source_type` 在编译时由 `source_type` 的 `Element` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L373)

<a id="body-ca1528f83e1730"></a> `FindDefaultMma`。`DefaultMma_` 通过 `DefaultMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA_`, `LayoutA_`, `kAlignmentA`, `ElementB_`, `LayoutB_`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `3`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L155)

<a id="body-7fac2c4a183153"></a> `FindDefaultMma`。`DefaultMma_` 通过 `DefaultMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA_`, `LayoutA_`, `kAlignmentA`, `ElementB_`, `LayoutB_`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `3`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L155)

<a id="body-f0e0e8432d85e7"></a> `FindDefaultMma`。`DefaultMma_` 通过 `DefaultMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA_`, `LayoutA_`, `kAlignmentA`, `ElementB_`, `LayoutB_`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `3`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L155)

<a id="body-dabc34bedf59ac"></a> `FindDefaultMma`。`DefaultMma` 通过 `DefaultMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `Stages`, `Operator`, `AccumulatorsInRowMajor`, `SharedMemoryClear`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L93)

<a id="body-23fc98f87be70b"></a> `FindDefaultMma`。`DefaultMma` 通过 `DefaultMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `Stages`, `Operator`, `AccumulatorsInRowMajor`, `SharedMemoryClear`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L93)

<a id="body-b4eacb1811c312"></a> `FindDefaultMma`。`DefaultMma` 通过 `DefaultMma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `Stages`, `Operator`, `AccumulatorsInRowMajor`, `SharedMemoryClear`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L93)

<a id="body-54b29e580fdbb1"></a> `FlashAttnConfig`。`TiledCopyQKVO` 通过 `make_tiled_copy` 由 atom 和线程/值布局构造搬运映射。参与该映射的实参包括 `Shape`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/cutlass/flash_attn_cute.cu#L45)

<a id="body-9704aa08f4f084"></a> `Flash_bwd_kernel_traits`。`GmemTiledCopydQaccumAtomicAdd` 通过 `make_tiled_copy` 由 atom 和线程/值布局构造搬运映射。参与该映射的实参包括 `ElementAccum`, `Layout`, `Shape`, `_8`, `_32`, `Stride`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L336)

<a id="body-bc379d015dbf08"></a> `Flash_bwd_kernel_traits`。`TiledMmaSdP` 通过 `TiledMMA` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `Base::MMA_Atom_Arch`, `Layout<Shape<Int<AtomLayoutMSdP>, Int<kNWarps / AtomLayoutMSdP>, _1>>`, `Tile<Int<16 * AtomLayoutMSdP>, Int<16 * kNWarps / AtomLayoutMSdP>, _16>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L195)

<a id="body-8543ce1218849b"></a> `Flash_bwd_kernel_traits`。`TiledMmadKV` 通过 `TiledMMA` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `Base::MMA_Atom_Arch`, `Layout<Shape<Int<AtomLayoutNdKV>, Int<kNWarps / AtomLayoutNdKV>, _1>>`, `Tile<Int<16 * AtomLayoutNdKV>, Int<16 * kNWarps / AtomLayoutNdKV>, _16>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L200)

<a id="body-d05f018e59169a"></a> `Flash_bwd_kernel_traits`。`TiledMmadQ` 通过 `TiledMMA` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `Base::MMA_Atom_Arch`, `Layout<Shape<Int<AtomLayoutMdQ>, Int<kNWarps / AtomLayoutMdQ>, _1>>`, `Tile<Int<16 * AtomLayoutMdQ>, Int<16 * kNWarps / AtomLayoutMdQ>, _16>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L205)

<a id="body-285e717a83b94f"></a> `Fused_Moe_Kernel_traits_sm80`。`MMA_Atom_Arch` 通过 `conditional_t` 选择阶段中的矩阵指令，模板实参按此版声明的顺序为 `std::is_same_v<ElementInput, cutlass::half_t>`, `cute::MMA_Atom<cute::SM80_16x8x16_F32F16F16F32_TN>`, `cute::MMA_Atom<cute::SM80_16x8x16_F32BF16BF16F32_TN>`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L113)

<a id="body-14bf10853484eb"></a> `Fused_Moe_Kernel_traits_sm80`。`ThreadLayoutMNK` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `kTileM == 16`, `cute::Layout<cute::Shape<cute::_1, cute::Int<kWarpsCount / 1>, cute::_1>>`, `cute::Layout<cute::Shape<cute::_2, cute::Int<kWarpsCount / 2>, cute::_1>>`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L117)

<a id="body-a8b6050e2eecb9"></a> `Fwd_Sm100_Head128_Impl`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `HEAD_DIM_QK`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_fwd.h#L81)

<a id="body-f31875c3646d67"></a> `Fwd_Sm100_Head128_Small_TopK_Impl`。在 `run_fwd_for_small_topk_phase1_kernel` 实例中显式绑定 `SparseAttnFwdMode::Prefill, 512`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_fwd.h#L97)

<a id="body-34658feaf0bdf9"></a> `Fwd_Sm100_Head64_Impl`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `HEAD_DIM_QK`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_fwd.h#L63)

<a id="body-ec0ae6071f8173"></a> `Fwd_Sm90_Impl`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `HEAD_DIM_QK, HAVE_TOPK_LENGTH`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_fwd.h#L44)

<a id="body-11f67fed64457f"></a> `Gemm`。`GemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `SharedMemoryClearOption::kNone`, `GatherA`, `GatherB`, `ScatterD`, `PermuteDLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L264)

<a id="body-df9c0d862fe14b"></a> `Gemm`。`GemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `SharedMemoryClearOption::kNone`, `GatherA`, `GatherB`, `ScatterD`, `PermuteDLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm.h#L264)

<a id="body-865b6bd60623d3"></a> `Gemm`。`GemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `SharedMemoryClearOption::kNone`, `GatherA`, `GatherB`, `ScatterD`, `PermuteDLayout`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm.h#L264)

<a id="body-9170cbc984c870"></a> `Gemm`。`GemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `SharedMemoryClearOption::kNone`, `GatherA`, `GatherB`, `ScatterD`, `PermuteDLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm.h#L264)

<a id="body-48b5f37558b299"></a> `GemmArray`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_array.h#L249)

<a id="body-70778abefba818"></a> `GemmArray`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_array.h#L249)

<a id="body-13e2d85791197b"></a> `GemmArray`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_array.h#L249)

<a id="body-7d3ce029b07644"></a> `GemmArray`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_array.h#L249)

<a id="body-232982e67cbf18"></a> `GemmBatched`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L249)

<a id="body-9fdbc86d8f81c7"></a> `GemmBatched`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_batched.h#L249)

<a id="body-6269b914114acc"></a> `GemmBatched`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_batched.h#L249)

<a id="body-76ea3eb75cca52"></a> `GemmBatched`。`DefaultGemmKernel` 通过 `DefaultGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `false`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_batched.h#L249)

<a id="body-ba23d6f8faa5fe"></a> `GemmBlockwise`。`Epilogue` 通过 `DefaultEpilogueTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape`, `Mma::Operator`, `kPartitionsK`, `EpilogueOutputOp`, `EpilogueOutputOp::kCount`, `ScatterD`, `PermuteDLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_blockwise.h#L208)

<a id="body-715fa77ecf76e8"></a> `GemmBlockwise`。`GemmKernel` 通过 `GemmBlockwise` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementScale`, `LayoutScale`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `SharedMemoryClearOption::kNone`, `GatherA`, `GatherB`, `ScatterD`, `PermuteDLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L293)

<a id="body-7426d5dd1742e7"></a> `GemmBlockwise`。`Mma` 通过 `DefaultMmaBlockwise` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `layout::RowMajor`, `float`, `layout::RowMajor`, `arch::OpClassTensorOp`, `arch::Sm89`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `Stages`, `Operator`, `false`, `SharedMemoryClear`, `GatherA`, `GatherB`, `PermuteALayout`, `PermuteBLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_blockwise.h#L196)

<a id="body-14ce7e6b326e1d"></a> `GemmComplex`。`GemmKernel` 通过 `DefaultGemmComplex` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kTransformA`, `kTransformB`, `Operator`, `kSplitKSerial`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_complex.h#L252)

<a id="body-dc42b2c4ebc6ba"></a> `GemmComplex`。`GemmKernel` 通过 `DefaultGemmComplex` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kTransformA`, `kTransformB`, `Operator`, `kSplitKSerial`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L252)

<a id="body-00b5d13bec014c"></a> `GemmComplex`。`GemmKernel` 通过 `DefaultGemmComplex` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kTransformA`, `kTransformB`, `Operator`, `kSplitKSerial`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_complex.h#L252)

<a id="body-b2fcae68e1ec96"></a> `GemmComplex`。`GemmKernel` 通过 `DefaultGemmComplex` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kTransformA`, `kTransformB`, `Operator`, `kSplitKSerial`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_complex.h#L252)

<a id="body-218a2ab9cbd729"></a> `GemmLayernorm`。`EpilogueVisitor` 通过 `EpilogueVisitorLayerNorm` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape`, `DefaultGemmKernel::kThreadCount`, `DefaultGemmKernel::Epilogue::OutputTileIterator`, `DefaultGemmKernel::Epilogue::AccumulatorFragmentIterator::AccumulatorTile`, `ElementCompute`, `ElementVariance`, `ElementMean`, `ElementLayernormCompute`, `EpilogueFunctorOp`, `kIsShiftedVariance`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L793)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
