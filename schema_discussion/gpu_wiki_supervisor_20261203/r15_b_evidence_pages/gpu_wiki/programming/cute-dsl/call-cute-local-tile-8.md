# cute.local_tile · 调用时的参数与作用域（8）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ce3d946907d11b"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, vc, lane_in_group)`。 [gdn_decode_bf16_state.py 第 787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L787)

<a id="args-464e1544f32865"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, vd, lane_in_group)`。 [gdn_decode_bf16_state.py 第 792 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L792)

<a id="args-ebe37738500c4c"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_in_group)`。 [gdn_decode_bf16_state.py 第 481 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L481)

<a id="args-3bfceee696e3c2"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t_pre, i_h, lane_in_group)`。 [gdn_decode_bf16_state.py 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L295)

<a id="args-09df7a5757913e"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `o`，tile为 `(1, 1, 1, ILP4)`，tile 坐标为 `(i_n, i_t, i_hv, vb4 // ILP4)`。 [gdn_decode_bf16_state.py 第 822 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L822)

<a id="args-4654fce69e6b10"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_in_group)`。 [gdn_decode_bf16_state.py 第 478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L478)

<a id="args-8ddc96c724a1c4"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t_pre, i_h, lane_in_group)`。 [gdn_decode_bf16_state.py 第 291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L291)

<a id="args-5023b6b8ea92cf"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `sK`，tile为 `(1, vec_size)`，tile 坐标为 `(i_t, lane_in_group)`。 [gdn_decode_bf16_state.py 第 446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L446)

<a id="args-2665cc6f1f8543"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `sQ`，tile为 `(1, vec_size)`，tile 坐标为 `(i_t, lane_in_group)`。 [gdn_decode_bf16_state.py 第 445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L445)

<a id="args-7c8e744870266b"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `v`，tile为 `(1, 1, 1, ILP4)`，tile 坐标为 `(i_n, i_t, i_hv, vb4 // ILP4)`。 [gdn_decode_bf16_state.py 第 605 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L605)

<a id="args-0c339e0ac27ed4"></a> `gdn_decode_kernel_big_batch_nontranspose`：原 tensor为 `gSrc_batch`，tile为 `(TILE_K_NT, TILE_V_NT)`，tile 坐标为 `(0, None)`。 [gdn_decode_nontranspose.py 第 349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L349)

<a id="args-7f8e492dab94c0"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `gDst`，tile为 `(1, 1, 1, vec_size, 1)`，tile 坐标为 `(0, 0, row + row_offset, lane_id, v_tiles)`。 [gdn_decode_pretranspose.py 第 637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L637)

<a id="args-cb26fb13df9470"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `gDst`，tile为 `(1, 1, vec_size, 1)`，tile 坐标为 `(0, row + row_offset, lane_id, v_tiles)`。 [gdn_decode_pretranspose.py 第 643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L643)

<a id="args-ac2709f030f74b"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `gSrc_batch`，tile为 `(TILE_V, TILE_K)`，tile 坐标为 `(None, 0)`。 [gdn_decode_pretranspose.py 第 481 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L481)

<a id="args-642117e5cb840f"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `h0_source`，tile为 `(1, 1, TILE_V, TILE_K)`，tile 坐标为 `(out_pool_idx, i_hv, None, 0)`。 [gdn_decode_pretranspose.py 第 472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L472)

<a id="args-fccc5f3f11402d"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `h0_source`，tile为 `(1, TILE_V, TILE_K)`，tile 坐标为 `(state_idx, None, 0)`。 [gdn_decode_pretranspose.py 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L479)

<a id="args-f6f32039545e12"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_id)`。 [gdn_decode_pretranspose.py 第 506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L506)

<a id="args-a4b952acf1d1e3"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_id)`。 [gdn_decode_pretranspose.py 第 505 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L505)

<a id="args-3ae076f7154c8f"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `sData`，tile为 `(1, vec_size, 1)`，tile 坐标为 `(row + row_offset, lane_id, stage)`。 [gdn_decode_pretranspose.py 第 613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L613)

<a id="args-778e88fcc86093"></a> `gdn_decode_kernel_big_batch_pretranspose`：原 tensor为 `v`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_hv, lane_id)`。 [gdn_decode_pretranspose.py 第 516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L516)

<a id="args-b520471699b099"></a> `gdn_decode_kernel_small_batch_nontranspose`：原 tensor为 `gSrc_batch`，tile为 `(TILE_K_NT, TILE_V_SMALL_NT)`，tile 坐标为 `(0, None)`。 [gdn_decode_nontranspose.py 第 118 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L118)

<a id="args-2fc6371810b353"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `gDst`，tile为 `(1, 1, 1, vec_size, 1)`，tile 坐标为 `(0, 0, row + row_offset, lane_id, v_tiles)`。 [gdn_decode_pretranspose.py 第 326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L326)

<a id="args-b5a11685158de3"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `gDst`，tile为 `(1, 1, vec_size, 1)`，tile 坐标为 `(0, row + row_offset, lane_id, v_tiles)`。 [gdn_decode_pretranspose.py 第 332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L332)

<a id="args-c3553c76c46734"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `gSrc_batch`，tile为 `(TILE_V, TILE_K)`，tile 坐标为 `(None, 0)`。 [gdn_decode_pretranspose.py 第 168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L168)

<a id="args-fe6a7dc319d40f"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `h0_source`，tile为 `(1, 1, TILE_V, TILE_K)`，tile 坐标为 `(out_pool_idx, i_hv, None, 0)`。 [gdn_decode_pretranspose.py 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L159)

<a id="args-8668e89675faa4"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `h0_source`，tile为 `(1, TILE_V, TILE_K)`，tile 坐标为 `(state_idx, None, 0)`。 [gdn_decode_pretranspose.py 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L166)

<a id="args-16340390594e0d"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_id)`。 [gdn_decode_pretranspose.py 第 194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L194)

<a id="args-b3fd684c0269bc"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_id)`。 [gdn_decode_pretranspose.py 第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L193)

<a id="args-b3a606e11de9df"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `sData`，tile为 `(1, vec_size, 1)`，tile 坐标为 `(row + row_offset, lane_id, stage)`。 [gdn_decode_pretranspose.py 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L302)

<a id="args-18f93deba8e7c7"></a> `gdn_decode_kernel_small_batch_pretranspose`：原 tensor为 `v`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_hv, lane_id)`。 [gdn_decode_pretranspose.py 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L204)

<a id="args-6f2577661ab50d"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v0, lane_in_group)`。 [gdn_decode_mtp.py 第 746 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L746)

<a id="args-c743ed36feb50a"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v1, lane_in_group)`。 [gdn_decode_mtp.py 第 752 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L752)

<a id="args-bda409b81730b4"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v2, lane_in_group)`。 [gdn_decode_mtp.py 第 758 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L758)

<a id="args-1b1e436369f59d"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v3, lane_in_group)`。 [gdn_decode_mtp.py 第 764 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L764)

<a id="args-c7a9c2c0ac7a67"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v4, lane_in_group)`。 [gdn_decode_mtp.py 第 770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L770)

<a id="args-57b135bb95347d"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v5, lane_in_group)`。 [gdn_decode_mtp.py 第 776 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L776)

<a id="args-fd38ee8eefc056"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v6, lane_in_group)`。 [gdn_decode_mtp.py 第 782 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L782)

<a id="args-caef2cc4503ebe"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v7, lane_in_group)`。 [gdn_decode_mtp.py 第 788 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L788)

<a id="args-42671be0ae697b"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 1277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1277)

<a id="args-3b4109a92896d2"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 1283 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1283)

<a id="args-30e5e6cfba560a"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 1289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1289)

<a id="args-3a06dbe1ad8e3e"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 1295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1295)

<a id="args-0cd2b7f782f985"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_mtp.py 第 538 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L538)

<a id="args-3540c1529c43d4"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_mtp.py 第 541 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L541)

<a id="args-925a9319873ad9"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_mtp.py 第 544 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L544)

<a id="args-c02e85e3f3be8e"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_mtp.py 第 547 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L547)

<a id="args-ef76674e927159"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v4, lane_in_group)`。 [gdn_decode_mtp.py 第 550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L550)

<a id="args-e41439403ffd47"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v5, lane_in_group)`。 [gdn_decode_mtp.py 第 553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L553)

<a id="args-b7401690410694"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v6, lane_in_group)`。 [gdn_decode_mtp.py 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L556)

<a id="args-3eef6bdda91d84"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v7, lane_in_group)`。 [gdn_decode_mtp.py 第 559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L559)

<a id="args-924f096ae1e6dd"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_base_prefetch + 1, lane_in_group)`。 [gdn_decode_mtp.py 第 463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L463)

<a id="args-45ead5d505eb49"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_base_prefetch + 2, lane_in_group)`。 [gdn_decode_mtp.py 第 468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L468)

<a id="args-2b3faaf36097a9"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_base_prefetch + 3, lane_in_group)`。 [gdn_decode_mtp.py 第 473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L473)

<a id="args-64123c5e9c0c5b"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_base_prefetch, lane_in_group)`。 [gdn_decode_mtp.py 第 458 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L458)

<a id="args-41aee1ba45363c"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 928 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L928)

<a id="args-615274e667e26e"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 933 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L933)

<a id="args-9f670142b8bf84"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 938 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L938)

<a id="args-71033509f0362f"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 943 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L943)

<a id="args-1cbc25f7c051d8"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_mtp.py 第 867 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L867)

<a id="args-b1e096d48c305f"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_mtp.py 第 873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L873)

<a id="args-60d54c27e0a557"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_mtp.py 第 879 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L879)

<a id="args-fbe65e6a2e45bb"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_mtp.py 第 885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L885)

<a id="args-19d384b92377af"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v4, lane_in_group)`。 [gdn_decode_mtp.py 第 891 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L891)

<a id="args-0bf27d8d89d8a5"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v5, lane_in_group)`。 [gdn_decode_mtp.py 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L897)

<a id="args-d589d0c3968479"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v6, lane_in_group)`。 [gdn_decode_mtp.py 第 903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L903)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
