# PORTABLE · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5d57c43bede17"></a> `ffpa_attn_fwd_fp16_hdim704`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim704.cu#L62)

<a id="rule-f9fdcc28e3146"></a> `ffpa_attn_fwd_fp16_hdim768`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim768.cu#L62)

<a id="rule-4135eb395918e"></a> `ffpa_attn_fwd_fp16_hdim832`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim832.cu#L62)

<a id="rule-a72fb4104e443"></a> `ffpa_attn_fwd_fp16_hdim896`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim896.cu#L62)

<a id="rule-c5b04613dd739"></a> `ffpa_attn_fwd_fp16_hdim960`。MMA 组织 `kMmaAccFloat32PV` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim960.cu#L62)

<a id="rule-a547656f94837"></a> `ffpa_attn_fwd_fp16_hdim1024`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim1024.cu#L19)

<a id="rule-4cd87cc3b25ac"></a> `ffpa_attn_fwd_fp16_hdim1024`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim1024.cu#L55)

<a id="rule-5222fc318dcee"></a> `ffpa_attn_fwd_fp16_hdim256`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim256.cu#L19)

<a id="rule-0d1d324237dfa"></a> `ffpa_attn_fwd_fp16_hdim256`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim256.cu#L55)

<a id="rule-20701f751dab5"></a> `ffpa_attn_fwd_fp16_hdim320`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim320.cu#L19)

<a id="rule-37a2cfbcd4b7d"></a> `ffpa_attn_fwd_fp16_hdim320`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim320.cu#L55)

<a id="rule-b38058ae558f7"></a> `ffpa_attn_fwd_fp16_hdim384`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim384.cu#L19)

<a id="rule-9449e61fb0192"></a> `ffpa_attn_fwd_fp16_hdim384`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim384.cu#L55)

<a id="rule-b3140992d089e"></a> `ffpa_attn_fwd_fp16_hdim448`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim448.cu#L19)

<a id="rule-061000149a974"></a> `ffpa_attn_fwd_fp16_hdim448`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim448.cu#L55)

<a id="rule-8071297abe5cd"></a> `ffpa_attn_fwd_fp16_hdim512`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim512.cu#L19)

<a id="rule-07c7815b78400"></a> `ffpa_attn_fwd_fp16_hdim512`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim512.cu#L55)

<a id="rule-dfa3b90fe67de"></a> `ffpa_attn_fwd_fp16_hdim576`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim576.cu#L19)

<a id="rule-37b5376d164c6"></a> `ffpa_attn_fwd_fp16_hdim576`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim576.cu#L55)

<a id="rule-03d16738c2537"></a> `ffpa_attn_fwd_fp16_hdim640`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim640.cu#L19)

<a id="rule-b33d4d2ef54a5"></a> `ffpa_attn_fwd_fp16_hdim640`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim640.cu#L55)

<a id="rule-5f5826abb806e"></a> `ffpa_attn_fwd_fp16_hdim704`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim704.cu#L19)

<a id="rule-20e311242ea91"></a> `ffpa_attn_fwd_fp16_hdim704`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim704.cu#L55)

<a id="rule-0765c83507553"></a> `ffpa_attn_fwd_fp16_hdim768`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim768.cu#L19)

<a id="rule-1f5d32a290b10"></a> `ffpa_attn_fwd_fp16_hdim768`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim768.cu#L55)

<a id="rule-f25d7662fd3fe"></a> `ffpa_attn_fwd_fp16_hdim832`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim832.cu#L19)

<a id="rule-5f0ad218e5d33"></a> `ffpa_attn_fwd_fp16_hdim832`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim832.cu#L55)

<a id="rule-656d2376afb56"></a> `ffpa_attn_fwd_fp16_hdim896`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim896.cu#L19)

<a id="rule-4ca22a6d0a825"></a> `ffpa_attn_fwd_fp16_hdim896`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim896.cu#L55)

<a id="rule-77641d67e5c5b"></a> `ffpa_attn_fwd_fp16_hdim960`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim960.cu#L19)

<a id="rule-9161f511dde77"></a> `ffpa_attn_fwd_fp16_hdim960`。MMA 组织 `kMmaAccFloat32QK` 取 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim960.cu#L55)

<a id="rule-7b8e78c26d916"></a> `ffpa_attn_fwd_bf16_hdim1024`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim1024.cu#L19)

<a id="rule-03ab5f0de2400"></a> `ffpa_attn_fwd_bf16_hdim256`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim256.cu#L19)

<a id="rule-ac63686927f7c"></a> `ffpa_attn_fwd_bf16_hdim320`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim320.cu#L19)

<a id="rule-b47cb3c608c0c"></a> `ffpa_attn_fwd_bf16_hdim384`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim384.cu#L19)

<a id="rule-7d173ef00782f"></a> `ffpa_attn_fwd_bf16_hdim448`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim448.cu#L19)

<a id="rule-677b0143ab65a"></a> `ffpa_attn_fwd_bf16_hdim512`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim512.cu#L19)

<a id="rule-607b7e380069d"></a> `ffpa_attn_fwd_bf16_hdim576`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim576.cu#L19)

<a id="rule-cc6d8dee05a9e"></a> `ffpa_attn_fwd_bf16_hdim640`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim640.cu#L19)

<a id="rule-5cbc0f17debbf"></a> `ffpa_attn_fwd_bf16_hdim704`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim704.cu#L19)

<a id="rule-a3c02f0f03d7b"></a> `ffpa_attn_fwd_bf16_hdim768`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim768.cu#L19)

<a id="rule-636e17ddf9681"></a> `ffpa_attn_fwd_bf16_hdim832`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim832.cu#L19)

<a id="rule-39e8aff98e21f"></a> `ffpa_attn_fwd_bf16_hdim896`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim896.cu#L19)

<a id="rule-8b88801fc4a7f"></a> `ffpa_attn_fwd_bf16_hdim960`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_bf16_hdim960.cu#L19)

<a id="rule-8dec904d0dc67"></a> `ffpa_attn_fwd_fp16_hdim1024`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim1024.cu#L57)

<a id="rule-79deb46c4f6fa"></a> `ffpa_attn_fwd_fp16_hdim256`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim256.cu#L57)

<a id="rule-162dadc5c920f"></a> `ffpa_attn_fwd_fp16_hdim320`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim320.cu#L57)

<a id="rule-6b0bde7865a00"></a> `ffpa_attn_fwd_fp16_hdim384`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim384.cu#L57)

<a id="rule-a98c6494b7604"></a> `ffpa_attn_fwd_fp16_hdim448`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim448.cu#L57)

<a id="rule-1e6728f3bb179"></a> `ffpa_attn_fwd_fp16_hdim512`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim512.cu#L57)

<a id="rule-bb34f96b29bb8"></a> `ffpa_attn_fwd_fp16_hdim576`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim576.cu#L57)

<a id="rule-89daec338a66c"></a> `ffpa_attn_fwd_fp16_hdim640`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim640.cu#L57)

<a id="rule-005866738f1d5"></a> `ffpa_attn_fwd_fp16_hdim704`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim704.cu#L57)

<a id="rule-0a97abbc8a865"></a> `ffpa_attn_fwd_fp16_hdim768`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim768.cu#L57)

<a id="rule-0fb81ca54287b"></a> `ffpa_attn_fwd_fp16_hdim832`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim832.cu#L57)

<a id="rule-bd862e47bfd76"></a> `ffpa_attn_fwd_fp16_hdim896`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim896.cu#L57)

<a id="rule-87af4e513aa50"></a> `ffpa_attn_fwd_fp16_hdim960`。MMA 组织 `kMmaAccFloat32QK` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/generated/ffpa_attn_fwd_fp16_hdim960.cu#L57)

<a id="rule-7947311f9679b"></a> `launch_templates`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L327)

<a id="rule-809e8df594f22"></a> `flash_attn_mma_share_kv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L875)

<a id="rule-5eda3da8619e9"></a> `flash_attn_mma_share_kv_F32F16F16F32`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L887)

<a id="rule-e642749c362e6"></a> `flash_attn_mma_share_qkv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L778)

<a id="rule-33f448668c3f0"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L787)

<a id="rule-725dcbc2a579b"></a> `flash_attn_mma_split_kv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L831)

<a id="rule-dca1729163e35"></a> `flash_attn_mma_split_q`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L709)

<a id="rule-551a01c1ff695"></a> `flash_attn_mma_tiling_qk`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L869)

<a id="rule-04e05b389e501"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L877)

<a id="rule-9784642aeadb7"></a> `flash_attn_mma_tiling_qkv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L807)

<a id="rule-fcff04c9f842b"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L815)

<a id="rule-827328649783b"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L871)

<a id="rule-1c66445980f27"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L772)

<a id="rule-05e55d519b240"></a> `flash_attn_mma_share_qkv_Os2g`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_Os2g.cu#L764)

<a id="rule-bb61248e5a9cb"></a> `flash_attn_mma_tiling_qk_F32F16F16F32_rr`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_tiling_qk_F32F16F16F32_rr.cu#L815)

<a id="rule-d7f5ffb8423ea"></a> `flash_attn_mma_share_kv_swizzle_q`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_q.cu#L951)

<a id="rule-0c10e7800ede0"></a> `flash_attn_mma_share_kv_swizzle_qk`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qk.cu#L965)

<a id="rule-5a581c6504f5c"></a> `flash_attn_mma_share_kv_swizzle_qkv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_kv_swizzle_qkv.cu#L984)

<a id="rule-3c24a66aef7f2"></a> `flash_attn_mma_share_qkv_swizzle_q`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_q.cu#L841)

<a id="rule-a5c760cc4bef8"></a> `flash_attn_mma_share_qkv_swizzle_qk`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qk.cu#L855)

<a id="rule-05c7001957125"></a> `flash_attn_mma_share_qkv_swizzle_qkv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_share_qkv_swizzle_qkv.cu#L866)

<a id="rule-0f2ee7cf987e0"></a> `flash_attn_mma_tiling_qk_swizzle_q`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_q.cu#L1006)

<a id="rule-b48e740b66947"></a> `flash_attn_mma_tiling_qk_swizzle_qk`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qk.cu#L1007)

<a id="rule-601c2484ac870"></a> `flash_attn_mma_tiling_qk_swizzle_qkv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qk_swizzle_qkv.cu#L988)

<a id="rule-4fcfd0fa4752e"></a> `flash_attn_mma_tiling_qkv_swizzle_q`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q.cu#L945)

<a id="rule-f414da49cadbf"></a> `flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_q_F32F16F16F32.cu#L920)

<a id="rule-b9f8e1bd17ae3"></a> `flash_attn_mma_tiling_qkv_swizzle_qk`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk.cu#L948)

<a id="rule-3543ccf651f6d"></a> `flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qk_F32F16F16F32.cu#L923)

<a id="rule-ab45eb6acfbda"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv.cu#L949)

<a id="rule-e213885b9c4f8"></a> `flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomK` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/swizzle/flash_attn_mma_tiling_qkv_swizzle_qkv_F32F16F16F32.cu#L956)

<a id="rule-f441c9dd76ff6"></a> `launch_templates`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/launch_templates.cuh#L325)

<a id="rule-0ce9e912279da"></a> `flash_attn_mma_share_kv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv.cu#L873)

<a id="rule-c1e2a5e6f361f"></a> `flash_attn_mma_share_kv_F32F16F16F32`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_kv_F32F16F16F32.cu#L885)

<a id="rule-69f1e020335be"></a> `flash_attn_mma_share_qkv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv.cu#L776)

<a id="rule-e763f0f26a6d0"></a> `flash_attn_mma_share_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_share_qkv_F32F16F16F32.cu#L785)

<a id="rule-386d4c5905be0"></a> `flash_attn_mma_split_kv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_kv.cu#L829)

<a id="rule-ee01ff9b96502"></a> `flash_attn_mma_split_q`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_split_q.cu#L707)

<a id="rule-dff21ea9fbb2c"></a> `flash_attn_mma_tiling_qk`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk.cu#L867)

<a id="rule-b60df77ce73b9"></a> `flash_attn_mma_tiling_qk_F32F16F16F32`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qk_F32F16F16F32.cu#L875)

<a id="rule-f1dcab9114825"></a> `flash_attn_mma_tiling_qkv`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv.cu#L805)

<a id="rule-299539d4703c4"></a> `flash_attn_mma_tiling_qkv_F32F16F16F32`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/basic/flash_attn_mma_tiling_qkv_F32F16F16F32.cu#L813)

<a id="rule-7b11958508291"></a> `flash_attn_mma_share_kv_F32F16F16F32_rr`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_kv_F32F16F16F32_rr.cu#L869)

<a id="rule-743df6b4338bb"></a> `flash_attn_mma_share_qkv_F32F16F16F32_rr`。MMA 组织 `kMmaAtomM` 取 `16`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/mma/others/flash_attn_mma_share_qkv_F32F16F16F32_rr.cu#L770)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
