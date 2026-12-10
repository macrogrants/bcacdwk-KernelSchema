# cute.local_tile · 调用时的参数与作用域（9）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-bf5f5a08c8d094"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v7, lane_in_group)`。 [gdn_decode_mtp.py 第 909 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L909)

<a id="args-a7fa40e6ff6e47"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 1308 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1308)

<a id="args-ab9644f46404f1"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 1314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1314)

<a id="args-205ea2a55545d0"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 1320 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1320)

<a id="args-f0ccdac003cfaa"></a> `gdn_verify_kernel_mtp`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 1326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1326)

<a id="args-f47ef4a9af4ac7"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v0, lane_in_group)`。 [gdn_decode_mtp.py 第 683 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L683)

<a id="args-21d23385d61833"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v1, lane_in_group)`。 [gdn_decode_mtp.py 第 689 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L689)

<a id="args-40aa08cd9695c2"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v2, lane_in_group)`。 [gdn_decode_mtp.py 第 695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L695)

<a id="args-90d1bff48e24d1"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v3, lane_in_group)`。 [gdn_decode_mtp.py 第 701 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L701)

<a id="args-a1c0fbea0bf6fa"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v4, lane_in_group)`。 [gdn_decode_mtp.py 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L707)

<a id="args-09ae59c61cf6d1"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v5, lane_in_group)`。 [gdn_decode_mtp.py 第 713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L713)

<a id="args-07ab59ed53ca74"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v6, lane_in_group)`。 [gdn_decode_mtp.py 第 719 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L719)

<a id="args-f95b995c839c3d"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v7, lane_in_group)`。 [gdn_decode_mtp.py 第 725 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L725)

<a id="args-d08921fdd4ca00"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 1241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1241)

<a id="args-a4589aac5f2ae7"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 1247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1247)

<a id="args-4d919e42a5d8cc"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 1253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1253)

<a id="args-5a9aefd85d58e3"></a> `gdn_verify_kernel_mtp`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 1259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1259)

<a id="args-b9569659d71017"></a> `gdn_verify_kernel_mtp`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L370)

<a id="args-cfedc72a7d804f"></a> `gdn_verify_kernel_mtp`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L367)

<a id="args-811c9c01391f4d"></a> `gdn_verify_kernel_mtp`：原 tensor为 `sK`，tile为 `(1, vec_size)`，tile 坐标为 `(i_t, lane_in_group)`。 [gdn_decode_mtp.py 第 575 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L575)

<a id="args-2d652cdec04603"></a> `gdn_verify_kernel_mtp`：原 tensor为 `sQ`，tile为 `(1, vec_size)`，tile 坐标为 `(i_t, lane_in_group)`。 [gdn_decode_mtp.py 第 572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L572)

<a id="args-51112bc421041f"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 2003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2003)

<a id="args-900beae6f999d8"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 2009 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2009)

<a id="args-0c16f10f963f76"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 2015 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2015)

<a id="args-00ce4234aceb89"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h0_source`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 2021 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2021)

<a id="args-56f641d0a499c6"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 1822 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1822)

<a id="args-a01fb5e23cc97a"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 1827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1827)

<a id="args-356f54e700c511"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 1832 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1832)

<a id="args-16d099aeb58659"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_read_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 1837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1837)

<a id="args-c64263ab250f8c"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 2135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2135)

<a id="args-07fc605a338923"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 2141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2141)

<a id="args-bad58fc38ec539"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 2147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2147)

<a id="args-36e7745234a533"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `h_write_view`，tile为 `(1, vec_size)`，tile 坐标为 `(v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 2153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2153)

<a id="args-9cb25b6d21b7bc"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_a, lane_in_group)`。 [gdn_decode_mtp.py 第 1967 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1967)

<a id="args-b8370438c7863c"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_b, lane_in_group)`。 [gdn_decode_mtp.py 第 1973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1973)

<a id="args-21c93f0e8d846c"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_c, lane_in_group)`。 [gdn_decode_mtp.py 第 1979 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1979)

<a id="args-27445e94e7b9b8"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, v_idx_d, lane_in_group)`。 [gdn_decode_mtp.py 第 1985 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1985)

<a id="args-b2d557340ad1e1"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, 0, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 1851 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1851)

<a id="args-ad251d675968fd"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t + 1, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 2113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2113)

<a id="args-02438eaf31c72f"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `k`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 2200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2200)

<a id="args-d1062556dd95fa"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, 0, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 1848 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1848)

<a id="args-f730c3f5151a9c"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t + 1, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 2108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2108)

<a id="args-6674d74f232169"></a> `gdn_verify_kernel_mtp_inline`：原 tensor为 `q`，tile为 `(1, 1, 1, vec_size)`，tile 坐标为 `(i_n, i_t, i_h, lane_in_group)`。 [gdn_decode_mtp.py 第 2197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2197)

<a id="args-857a42742aad87"></a> `gdn_wide_vec_kernel`：原 tensor为 `_ph_slot_view`，tile为 `(1, vec)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1353)

<a id="args-3ee3389af33037"></a> `gdn_wide_vec_kernel`：原 tensor为 `_ph_slot_view`，tile为 `(1, vec)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1354 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1354)

<a id="args-7a338d0ceb633f"></a> `gdn_wide_vec_kernel`：原 tensor为 `_ph_slot_view`，tile为 `(1, vec)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1355)

<a id="args-cb90689325de5f"></a> `gdn_wide_vec_kernel`：原 tensor为 `_ph_slot_view`，tile为 `(1, vec)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1356 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1356)

<a id="args-983f613b0e7aaa"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1212)

<a id="args-5f4674487b9854"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1213)

<a id="args-9857924475c69a"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1214)

<a id="args-6a48f8c73220b0"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1215)

<a id="args-5ee094f78d4b1c"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v_base_pre + 0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1040 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1040)

<a id="args-495868792ae694"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v_base_pre + 1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1043 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1043)

<a id="args-1b73797a928e63"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v_base_pre + 2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1046 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1046)

<a id="args-7808fd934b182c"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec)`，tile 坐标为 `(v_base_pre + 3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1049 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1049)

<a id="args-90176e4fc7c007"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1856 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1856)

<a id="args-8a62dfdff532a1"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1857 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1857)

<a id="args-e79f48af47b756"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1858)

<a id="args-72d73526baf0e5"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1859 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1859)

<a id="args-30230cc7f98107"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1227)

<a id="args-b1c9118d00f2d9"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1228)

<a id="args-d069bac60789df"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v2, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1229)

<a id="args-c0047abc8bc398"></a> `gdn_wide_vec_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec)`，tile 坐标为 `(v3, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1230)

<a id="args-0d084e415e7a4c"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v0, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1315)

<a id="args-e931aef22cbaff"></a> `gdn_wide_vec_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec)`，tile 坐标为 `(flat_idx, v1, lane_in_group)`。 [gdn_decode_bf16_state.py 第 1318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1318)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
