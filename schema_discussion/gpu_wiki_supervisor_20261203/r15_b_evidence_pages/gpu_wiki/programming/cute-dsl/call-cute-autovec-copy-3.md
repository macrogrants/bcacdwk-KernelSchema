# cute.autovec_copy · 调用时的参数与作用域（3）

根据两侧视图可证明的连续性和对齐选择向量搬运。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1326aa0a6d079a"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (1, None))`，`inter_tile_b`。 [gdn_decode_mtp.py 第 1252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1252)

<a id="args-574668c1fb279b"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (1, None))`，`it1`。 [gdn_decode_mtp.py 第 694 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L694)

<a id="args-8313733d54c4bf"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (2, None))`，`fla_t2`。 [gdn_decode_mtp.py 第 763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L763)

<a id="args-a8789df14bbcd9"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (2, None))`，`fla_t_c`。 [gdn_decode_mtp.py 第 1294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1294)

<a id="args-36eac97dcb3c07"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (2, None))`，`h_tile_out_c`。 [gdn_decode_mtp.py 第 1325 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1325)

<a id="args-dccc1775daeb66"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (2, None))`，`ht_o2`。 [gdn_decode_mtp.py 第 884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L884)

<a id="args-78a9093fb87738"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (2, None))`，`inter_tile_c`。 [gdn_decode_mtp.py 第 1258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1258)

<a id="args-b54fa0e6dc3cee"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (2, None))`，`it2`。 [gdn_decode_mtp.py 第 700 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L700)

<a id="args-9f3b246c33b552"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (3, None))`，`fla_t3`。 [gdn_decode_mtp.py 第 769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L769)

<a id="args-07fdae281034f4"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (3, None))`，`fla_t_d`。 [gdn_decode_mtp.py 第 1300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1300)

<a id="args-590da3cfbd25ac"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (3, None))`，`h_tile_out_d`。 [gdn_decode_mtp.py 第 1331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1331)

<a id="args-1a9ee28db62a20"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (3, None))`，`ht_o3`。 [gdn_decode_mtp.py 第 890 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L890)

<a id="args-6c50f769836943"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (3, None))`，`inter_tile_d`。 [gdn_decode_mtp.py 第 1264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1264)

<a id="args-c4af7d86434871"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (3, None))`，`it3`。 [gdn_decode_mtp.py 第 706 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L706)

<a id="args-4eef757b673fe1"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (4, None))`，`fla_t4`。 [gdn_decode_mtp.py 第 775 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L775)

<a id="args-d546e467065f1d"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (4, None))`，`ht_o4`。 [gdn_decode_mtp.py 第 896 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L896)

<a id="args-3dbec4751d85dc"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (4, None))`，`it4`。 [gdn_decode_mtp.py 第 712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L712)

<a id="args-97e08c9c5343c7"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (5, None))`，`fla_t5`。 [gdn_decode_mtp.py 第 781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L781)

<a id="args-9ee14061d2a6b5"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (5, None))`，`ht_o5`。 [gdn_decode_mtp.py 第 902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L902)

<a id="args-274c92bcd6c757"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (5, None))`，`it5`。 [gdn_decode_mtp.py 第 718 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L718)

<a id="args-eb84a7a44d6b01"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (6, None))`，`fla_t6`。 [gdn_decode_mtp.py 第 787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L787)

<a id="args-87002b3430d5ff"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (6, None))`，`ht_o6`。 [gdn_decode_mtp.py 第 908 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L908)

<a id="args-e1ddba70c14696"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (6, None))`，`it6`。 [gdn_decode_mtp.py 第 724 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L724)

<a id="args-172c5bdef4d57a"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (7, None))`，`fla_t7`。 [gdn_decode_mtp.py 第 793 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L793)

<a id="args-a2e3f5d13186a8"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (7, None))`，`ht_o7`。 [gdn_decode_mtp.py 第 914 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L914)

<a id="args-23613307a44fe9"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (7, None))`，`it7`。 [gdn_decode_mtp.py 第 730 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L730)

<a id="args-5410150be4c2ed"></a> `gdn_verify_kernel_mtp`：`h_tile_a`，`cute.slice_(r_h, (0, None))`。 [gdn_decode_mtp.py 第 948 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L948)

<a id="args-6674e1f445cfc9"></a> `gdn_verify_kernel_mtp`：`h_tile_b`，`cute.slice_(r_h, (1, None))`。 [gdn_decode_mtp.py 第 949 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L949)

<a id="args-e059f23d7e1e06"></a> `gdn_verify_kernel_mtp`：`h_tile_c`，`cute.slice_(r_h, (2, None))`。 [gdn_decode_mtp.py 第 950 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L950)

<a id="args-2cc2cf1ffbe70f"></a> `gdn_verify_kernel_mtp`：`h_tile_d`，`cute.slice_(r_h, (3, None))`。 [gdn_decode_mtp.py 第 951 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L951)

<a id="args-a876440aa5dba5"></a> `gdn_verify_kernel_mtp`：`ht0`，`cute.slice_(r_h, (0, None))`。 [gdn_decode_mtp.py 第 562 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L562)

<a id="args-60fc06b375cd3f"></a> `gdn_verify_kernel_mtp`：`ht1`，`cute.slice_(r_h, (1, None))`。 [gdn_decode_mtp.py 第 563 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L563)

<a id="args-9e720bca64cad4"></a> `gdn_verify_kernel_mtp`：`ht2`，`cute.slice_(r_h, (2, None))`。 [gdn_decode_mtp.py 第 564 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L564)

<a id="args-68c279e37321a0"></a> `gdn_verify_kernel_mtp`：`ht3`，`cute.slice_(r_h, (3, None))`。 [gdn_decode_mtp.py 第 565 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L565)

<a id="args-58f7e4ed4a48a8"></a> `gdn_verify_kernel_mtp`：`ht4`，`cute.slice_(r_h, (4, None))`。 [gdn_decode_mtp.py 第 566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L566)

<a id="args-f7a912d634adf7"></a> `gdn_verify_kernel_mtp`：`ht5`，`cute.slice_(r_h, (5, None))`。 [gdn_decode_mtp.py 第 567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L567)

<a id="args-afac030aba46f7"></a> `gdn_verify_kernel_mtp`：`ht6`，`cute.slice_(r_h, (6, None))`。 [gdn_decode_mtp.py 第 568 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L568)

<a id="args-607962eb16f869"></a> `gdn_verify_kernel_mtp`：`ht7`，`cute.slice_(r_h, (7, None))`。 [gdn_decode_mtp.py 第 569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L569)

<a id="args-aceb4b34667d45"></a> `gdn_verify_kernel_mtp`：`k_tile`，`r_k_bf16`。 [gdn_decode_mtp.py 第 374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L374)

<a id="args-056e81580b6ce3"></a> `gdn_verify_kernel_mtp`：`pf_a`，`cute.slice_(r_h, (0, None))`。 [gdn_decode_mtp.py 第 478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L478)

<a id="args-a9aa6d50279498"></a> `gdn_verify_kernel_mtp`：`pf_b`，`cute.slice_(r_h, (1, None))`。 [gdn_decode_mtp.py 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L479)

<a id="args-55ebf6c8f50741"></a> `gdn_verify_kernel_mtp`：`pf_c`，`cute.slice_(r_h, (2, None))`。 [gdn_decode_mtp.py 第 480 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L480)

<a id="args-e9ded5ca6013a6"></a> `gdn_verify_kernel_mtp`：`pf_d`，`cute.slice_(r_h, (3, None))`。 [gdn_decode_mtp.py 第 481 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L481)

<a id="args-06b7f84a613709"></a> `gdn_verify_kernel_mtp`：`q_tile`，`r_q_bf16`。 [gdn_decode_mtp.py 第 373 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L373)

<a id="args-11ebdbb4189965"></a> `gdn_verify_kernel_mtp`：`sK_tile`，`r_k`。 [gdn_decode_mtp.py 第 579 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L579)

<a id="args-c42e47d9b4ec9c"></a> `gdn_verify_kernel_mtp`：`sQ_tile`，`r_q`。 [gdn_decode_mtp.py 第 578 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L578)

<a id="args-096c8a1ea53a32"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (0, None))`，`fla_t_a`。 [gdn_decode_mtp.py 第 2008 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2008)

<a id="args-fd5cc265207996"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (0, None))`，`h_tile_out_a`。 [gdn_decode_mtp.py 第 2140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2140)

<a id="args-ec308a01259c8d"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (0, None))`，`inter_tile_a`。 [gdn_decode_mtp.py 第 1972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1972)

<a id="args-87c5ac091e036c"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (1, None))`，`fla_t_b`。 [gdn_decode_mtp.py 第 2014 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2014)

<a id="args-30224c103b735d"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (1, None))`，`h_tile_out_b`。 [gdn_decode_mtp.py 第 2146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2146)

<a id="args-04a2161ac62c58"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (1, None))`，`inter_tile_b`。 [gdn_decode_mtp.py 第 1978 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1978)

<a id="args-60aceab2df8b11"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (2, None))`，`fla_t_c`。 [gdn_decode_mtp.py 第 2020 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2020)

<a id="args-9da2339de5ea57"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (2, None))`，`h_tile_out_c`。 [gdn_decode_mtp.py 第 2152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2152)

<a id="args-b5d816d71d74db"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (2, None))`，`inter_tile_c`。 [gdn_decode_mtp.py 第 1984 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1984)

<a id="args-93d790b569e1e2"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (3, None))`，`fla_t_d`。 [gdn_decode_mtp.py 第 2026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2026)

<a id="args-4ce8d10da5f22a"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (3, None))`，`h_tile_out_d`。 [gdn_decode_mtp.py 第 2158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2158)

<a id="args-e69f4a7f0e56b2"></a> `gdn_verify_kernel_mtp_inline`：`cute.slice_(r_h, (3, None))`，`inter_tile_d`。 [gdn_decode_mtp.py 第 1990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1990)

<a id="args-d9e65ac81b9c94"></a> `gdn_verify_kernel_mtp_inline`：`h_tile_a`，`cute.slice_(r_h, (0, None))`。 [gdn_decode_mtp.py 第 1842 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1842)

<a id="args-c4d83f8e174a64"></a> `gdn_verify_kernel_mtp_inline`：`h_tile_b`，`cute.slice_(r_h, (1, None))`。 [gdn_decode_mtp.py 第 1843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1843)

<a id="args-32f6d80a7f6f27"></a> `gdn_verify_kernel_mtp_inline`：`h_tile_c`，`cute.slice_(r_h, (2, None))`。 [gdn_decode_mtp.py 第 1844 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1844)

<a id="args-f93ae9f0f977ef"></a> `gdn_verify_kernel_mtp_inline`：`h_tile_d`，`cute.slice_(r_h, (3, None))`。 [gdn_decode_mtp.py 第 1845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1845)

<a id="args-9fbed9c45deec2"></a> `gdn_verify_kernel_mtp_inline`：`k_tile`，`r_k_bf16`。 [gdn_decode_mtp.py 第 1855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1855)

<a id="args-fadd874a281262"></a> `gdn_verify_kernel_mtp_inline`：`q_tile`，`r_q_bf16`。 [gdn_decode_mtp.py 第 1854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1854)

<a id="args-4b6ffdc4ce776d"></a> `gdn_wide_vec_kernel`：`ht0`，`r_hb0`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.EVICT_FIRST`。 [gdn_decode_bf16_state.py 第 1236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1236)

[返回cute.autovec_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
