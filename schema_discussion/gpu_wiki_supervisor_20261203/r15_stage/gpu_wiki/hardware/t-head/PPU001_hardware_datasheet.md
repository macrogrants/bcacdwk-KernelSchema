# PPU001 硬件与适用口径

确定是否发生共享内存 bank conflict 时，按 PPU001 的 32 个 bank 与每 bank 4 B 映射地址。PPU0015 的项目路径限制单独标注。 [Wiki 入口](../../README.md)


<a id="shared-memory"></a>

### 共享存储与 bank



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-b6e9c2cddb4a"></a>SMEM banks | 32 banks | ppu001, ppu0015 · 项目说明：同 warp 不同地址命中同 bank 的 stride 实验；计有效 GB/s 与相对效率，未见实值。 · 测试配置 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/smem_bank_conflict/README.md#L5) |
| <a id="v-63a2fa573780"></a>bank width | 4 B | ppu001, ppu0015 · 项目说明：同 warp 不同地址命中同 bank 的 stride 实验；计有效 GB/s 与相对效率，未见实值。 · 测试配置 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/smem_bank_conflict/README.md#L5) |



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-0901e848ac1a"></a>SMEM banks | 32 banks | ppu001, ppu0015（库或项目条件）；项目说明：同 warp 不同地址命中同 bank 的 stride 实验；计有效 GB/s 与相对效率，未见实值。 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/smem_bank_conflict/README.md#L5) |
| <a id="v-145ab08669dd"></a>bank width | 4 B | ppu001, ppu0015（库或项目条件）；项目说明：同 warp 不同地址命中同 bank 的 stride 实验；计有效 GB/s 与相对效率，未见实值。 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/smem_bank_conflict/README.md#L5) |



<a id="software-target-presets-sm-count-20"></a>

### 软件预设 / sm count 20


按 target 在同版完整参数表中定位 `sm_count_20`。不同 target 只有在各列完全相同时才共用一行。[查看具名配置](#v-31c77c7ba370)


**固定软件选型或实现条件**

适用范围：reference-projects/FlashMLA-for-sail（库或项目条件）；reference-projects/FlashMLA-for-sail

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-9e6c1e524f03"></a>sm_count = 20 | sm_count=20 | [common.h L97](https://github.com/t-head/FlashMLA-for-sail/blob/8290ad99c77ebe884a68a2582d6e4f34820d3742/csrc/api/common.h#L97) |
| <a id="v-31c77c7ba370"></a>sm_count = 20 | sm_count=20 | [splitkv_mla_kernel.cuh L1905](https://github.com/t-head/FlashMLA-for-sail/blob/8290ad99c77ebe884a68a2582d6e4f34820d3742/csrc/ppu/decode/dense/splitkv_mla_kernel.cuh#L1905) |
| <a id="v-89ada0874b5f"></a>sm_count = 20 | sm_count=20 | [sparse_decode_wg.cuh L3116](https://github.com/t-head/FlashMLA-for-sail/blob/8290ad99c77ebe884a68a2582d6e4f34820d3742/csrc/ppu/decode/sparse/sparse_decode_wg.cuh#L3116) |
| <a id="v-8a8426cb1240"></a>sm_count = 20 | sm_count=20 | [sparse_decode_wg.cuh L3168](https://github.com/t-head/FlashMLA-for-sail/blob/8290ad99c77ebe884a68a2582d6e4f34820d3742/csrc/ppu/decode/sparse/sparse_decode_wg.cuh#L3168) |
| <a id="v-39cfe0dfb2d0"></a>sm_count = 20 | sm_count=20 | [sparse_prefill_wg.cuh L1682](https://github.com/t-head/FlashMLA-for-sail/blob/8290ad99c77ebe884a68a2582d6e4f34820d3742/csrc/ppu/prefill/sparse/sparse_prefill_wg.cuh#L1682) |
| <a id="v-864bb81fc9f3"></a>sm_count = 20 | sm_count=20 | [utils.h L533](https://github.com/t-head/FlashMLA-for-sail/blob/8290ad99c77ebe884a68a2582d6e4f34820d3742/csrc/utils.h#L533) |
| <a id="v-c214fa5b3b09"></a>sm_count = 20 | sm_count=20 | [utils.h L568](https://github.com/t-head/FlashMLA-for-sail/blob/8290ad99c77ebe884a68a2582d6e4f34820d3742/csrc/utils.h#L568) |
