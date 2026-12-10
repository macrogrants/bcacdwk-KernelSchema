# SM103 · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-49a1e1ae0e92c"></a> `::mma_init`。MMA 组织 `MMA_K_SF` 取 `shape<2>(CtaShape_MNK{}) / 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L806)

<a id="rule-5610624154344"></a> `::mma_init`。MMA 组织 `MMA_M` 取 `size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L934)

<a id="rule-48eb57469969c"></a> `::mma_init`。MMA 组织 `MMA_M` 取 `size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L804)

<a id="rule-582c5d52624bb"></a> `::mma_init`。MMA 组织 `MMA_M` 取 `size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L937)

<a id="rule-fc7b48f05fed4"></a> `::mma_init`。MMA 组织 `MMA_M` 取 `size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L934)

<a id="rule-4a5c55d1b5594"></a> `::mma_init`。MMA 组织 `MMA_M` 取 `size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L807)

<a id="rule-66cc8f3a54dc4"></a> `::mma_init`。MMA 组织 `MMA_M` 取 `size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L804)

<a id="rule-38d2fc705642b"></a> `::mma_init`。MMA 组织 `MMA_N_SF` 取 `CTA_N_SF`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L935)

<a id="rule-d97277f4e307d"></a> `::mma_init`。MMA 组织 `MMA_N_SF` 取 `CTA_N_SF`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L805)

<a id="rule-13eb9e82dd1f4"></a> `::mma_init`。MMA 组织 `MMA_N_SF` 取 `CTA_N_SF`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L938)

<a id="rule-7d4e749a87854"></a> `::mma_init`。MMA 组织 `MMA_N_SF` 取 `CTA_N_SF`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L935)

<a id="rule-33364e8095599"></a> `::mma_init`。MMA 组织 `MMA_N_SF` 取 `CTA_N_SF`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L808)

<a id="rule-d8e1d0995b8e4"></a> `::mma_init`。MMA 组织 `MMA_N_SF` 取 `CTA_N_SF`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L805)

<a id="rule-5f24535e599f3"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L536)

<a id="rule-73fd84b342929"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L459)

<a id="rule-a7d26a64b8deb"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L528)

<a id="rule-ab561ad4eb84e"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L528)

<a id="rule-dd9ff3132a2fa"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L536)

<a id="rule-9501ad46484a3"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L528)

<a id="rule-da4bf66f4da7c"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L459)

<a id="rule-df041351bc6cd"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L451)

<a id="rule-c277bc54fe764"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L451)

<a id="rule-707bb3ff7ece2"></a> `::operator()`。MMA 组织 `has_mma_peer_cta` 取 `size(AtomThrShapeMNK{}) == 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L451)

<a id="rule-c45b76e51fd73"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L78)

<a id="rule-630a9bf78e0bd"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L78)

<a id="rule-f48eb3f198776"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L78)

<a id="rule-2cef6ee39a1c8"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfa_bytes` 取 `size(filter_zeros(TileShapeSFA{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L78)

<a id="rule-261a9618ef2c3"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L79)

<a id="rule-cca8a6d2cd981"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L79)

<a id="rule-0944513e08bab"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L79)

<a id="rule-54974b9fcd891"></a> `::sm103_compute_stage_count_or_override_blockscaled`。scale factor 配置 `stage_sfb_bytes` 取 `size(filter_zeros(TileShapeSFB{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L79)

<a id="rule-7b394e25ef6fe"></a> `::sm103_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L75)

<a id="rule-965aba3201618"></a> `::sm103_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L75)

<a id="rule-c3ad84ca21918"></a> `::sm103_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L75)

<a id="rule-b2b219759ceea"></a> `::sm103_compute_stage_count_or_override_blockscaled`。流水模式 `mainloop_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L75)

<a id="rule-499c41d26c198"></a> `::sm103_sfa_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L278)

<a id="rule-7e76b1d7f6c82"></a> `::sm103_sfa_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L278)

<a id="rule-0562c3c3acef3"></a> `::sm103_sfa_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L278)

<a id="rule-634d1de18f5c8"></a> `::sm103_sfa_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L278)

<a id="rule-726ac262211f6"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N_SFB` 取 `(MMA_N == NonPow2N) ? NonPow2N_RoundUp : MMA_N`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L293)

<a id="rule-fac69c69906de"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N_SFB` 取 `(MMA_N == NonPow2N) ? NonPow2N_RoundUp : MMA_N`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L293)

<a id="rule-e20d108729c50"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N_SFB` 取 `(MMA_N == NonPow2N) ? NonPow2N_RoundUp : MMA_N`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L293)

<a id="rule-28cf74e402ce1"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N_SFB` 取 `(MMA_N == NonPow2N) ? NonPow2N_RoundUp : MMA_N`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L293)

<a id="rule-f28122d6038a2"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N` 取 `get<0>(MmaShapeB_NK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L288)

<a id="rule-8118ac4600375"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N` 取 `get<0>(MmaShapeB_NK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L288)

<a id="rule-d8510a34fa361"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N` 取 `get<0>(MmaShapeB_NK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L288)

<a id="rule-8fb10add50436"></a> `::sm103_sfb_smem_atom_layout`。MMA 组织 `MMA_N` 取 `get<0>(MmaShapeB_NK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L288)

<a id="rule-8107b83d9e263"></a> `::sm103_sfb_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L294)

<a id="rule-f8788c6fde74e"></a> `::sm103_sfb_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L294)

<a id="rule-843f6678d7e67"></a> `::sm103_sfb_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L294)

<a id="rule-f2c1dc349fd77"></a> `::sm103_sfb_smem_atom_layout`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `BlockScaleConfig::SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L294)

<a id="rule-e686ce509d5f2"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L285)

<a id="rule-93ceba6735927"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L267)

<a id="rule-d6a8791e619d1"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L285)

<a id="rule-f9b99811bf469"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L286)

<a id="rule-cc0013c374162"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L285)

<a id="rule-e5cbf2145912b"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L285)

<a id="rule-3d5706494c7e8"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L267)

<a id="rule-b230331af0c77"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L267)

<a id="rule-9e4b759ea066f"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L268)

<a id="rule-52224caf13d53"></a> `::to_underlying_arguments`。tile 配置 `NumEpilogueSubTiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L267)

<a id="rule-a63bb6a88c43e"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size(AtomThrID{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L430)

<a id="rule-ec4ca874007bb"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size(AtomThrID{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L430)

<a id="rule-0e6097e872cff"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size(AtomThrID{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L427)

<a id="rule-baed38b0d3297"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size(AtomThrID{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L430)

<a id="rule-8f9ee7626a5bb"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L439)

<a id="rule-b4da4b99a6d8e"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L439)

<a id="rule-9ea4744cf9373"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L436)

<a id="rule-f795092b96893"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L439)

<a id="rule-ff1a9c84b221a"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L476)

<a id="rule-d69515381b806"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L476)

<a id="rule-de3293c7145d5"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L473)

<a id="rule-a79f3de9c1e4c"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L476)

<a id="rule-b41f74db13ba8"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L472)

<a id="rule-de3c43fd24e77"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L472)

<a id="rule-79f1ba93c7fcd"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L469)

<a id="rule-c0f0e17399d29"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L472)

<a id="rule-fd8e5f6d59d97"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L468)

<a id="rule-3944097954580"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L468)

<a id="rule-1427f73ca6b3d"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L465)

<a id="rule-7d9d36d64c73f"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L468)

<a id="rule-8a391a4b349b4"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L469)

<a id="rule-21a87ff612bec"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L469)

<a id="rule-f40dc6e6e140f"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L466)

<a id="rule-0f55f885aff5e"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L469)

<a id="rule-0ec41f59ad7ef"></a> `CollectiveMma`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L128)

<a id="rule-55e8a50e630fb"></a> `CollectiveMma`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L128)

<a id="rule-1af204cb96a28"></a> `CollectiveMma`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L131)

<a id="rule-e0fea58ec51a3"></a> `CollectiveMma`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L128)

<a id="rule-38d549ded9d36"></a> `CollectiveMma`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L131)

<a id="rule-b251d3c669c80"></a> `CollectiveMma`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L128)

<a id="rule-5fd6014daec4f"></a> `CollectiveMma`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L276)

<a id="rule-331cec74bcded"></a> `CollectiveMma`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L279)

<a id="rule-d5cc3311bcaca"></a> `CollectiveMma`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L276)

<a id="rule-59dc9c9793728"></a> `CollectiveMma`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L151)

<a id="rule-a8c277869130f"></a> `CollectiveMma`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L151)

<a id="rule-5e68e260229f7"></a> `CollectiveMma`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L154)

<a id="rule-4ee21ee775293"></a> `CollectiveMma`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L151)

<a id="rule-a450a058ebe38"></a> `CollectiveMma`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L154)

<a id="rule-5d882a3af8a17"></a> `CollectiveMma`。缓冲区 `SF_BUFFERS_PER_TILE_K` 取 `SFVecSize == 16 ? 4 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L151)

[返回SM103 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-7a94cf2df)
