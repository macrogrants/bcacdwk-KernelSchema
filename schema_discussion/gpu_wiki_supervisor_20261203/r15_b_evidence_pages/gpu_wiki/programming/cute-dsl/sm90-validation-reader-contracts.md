# SM90 · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-8ad51c943a8a23"></a> `M % (atom_layout_m * 64) != 0 or N % (atom_layout_n * 8) != 0`。当 （`M % (atom_layout_m * 64)` 不等于 `0`） 或 （`N % (atom_layout_n * 8)` 不等于 `0`） 成立时，返回 None。 [sm90_config_search.py 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm90_config_search.py#L39)

<a id="read-48a069f3bdc5e2"></a> `head_dim != head_dim_v`。当 `head_dim` 不等于 `head_dim_v` 成立时，拒绝或抛错。 [_fwd_generic_sm90.py 第 18 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm90.py#L18)

<a id="read-6941ccf6faf3f6"></a> `head_dim != logical_head_dim_v`。当 `head_dim` 不等于 `logical_head_dim_v` 成立时，拒绝或抛错。 [_fwd_d384_sm90.py 第 37 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d384_sm90.py#L37)

<a id="read-2b1e544da8d3e4"></a> `head_dim < MIN_SUPPORTED_HEAD_DIM or head_dim > SM90_SUPPORTED_HEAD_DIM`。当 （`head_dim` 小于 `MIN_SUPPORTED_HEAD_DIM`） 或 （`head_dim` 大于 `SM90_SUPPORTED_HEAD_DIM`） 成立时，拒绝或抛错。 [_fwd_generic_sm90.py 第 23 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm90.py#L23)

<a id="read-6a58a6b6f1e90e"></a> `not MIN_SUPPORTED_HEAD_DIM <= head_dim <= D384_AWARE_HEAD_DIM`。当 以下条件不成立（`MIN_SUPPORTED_HEAD_DIM` 不超过 `head_dim` 不超过 `D384_AWARE_HEAD_DIM`） 成立时，拒绝或抛错。 [_fwd_d384_sm90.py 第 42 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d384_sm90.py#L42)

<a id="read-6250037cf61eff"></a> `smem > SMEM_LIMIT`。当 `smem` 大于 `SMEM_LIMIT` 成立时，返回 None。 [sm90_config_search.py 第 286 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm90_config_search.py#L286)

<a id="read-e1a98a266b2cd6"></a> `tile_n % 8 != 0`。当 `tile_n % 8` 不等于 `0` 成立时，返回 None。 [sm90_config_search.py 第 264 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm90_config_search.py#L264)

[返回SM90 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
