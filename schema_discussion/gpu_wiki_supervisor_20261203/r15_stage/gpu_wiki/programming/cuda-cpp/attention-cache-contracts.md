# 页式注意力与 latent cache · 哪个输入决定有效位置

给两个请求分别准备长度 2 和 1，使用不同物理页并让每页 V 不同。先按各自的 block table、cu_seqlens 与 KV 长度重建有效数据，再按 head 映射、mask/sink、缩放计算 softmax。改动只落在无效页时输出应保持；改变有效 V 时主输出改变，LSE 则由 logits 决定。

**受众和回源。** 这是原算子包用户可用的合同摘要，人工输入可自行构造。下文参考位置相对 `kernel_wiki/aka-cuda-operators-20261030/operators/`，固定树 `448ab852500e244b07dff024418c27e6d097f320`。原输入、原始时长和部署字段仍在原权限位置。

<a id="dual-cache-latent-bf16"></a> <a id="acceptance-dual-cache-latent-bf16"></a> **`dual_cache_latent_bf16`**。BF16 存储的 Q 与两份 cache 在参考中采用 FP32 运算，落 BF16 out。输入是已经选好的稀疏位置，RoPE、生成 top-k、写 cache、最终 output projection 不在这个算子边界。 返回输出 tensor。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#dual-cache-latent-bf16)

原包 `sparse_attention/dual_cache_latent_bf16/problem/reference.py:12`，候选 `solution.py:178` → `_run→self.ext.run@123`。

<a id="dual-cache-latent-fp8"></a> <a id="acceptance-dual-cache-latent-fp8"></a> **`dual_cache_latent_fp8`**。Q 和两份 cache 都要求 E4M3；query 最后维 512，head 数在 8/16/32/64/128 中选。该参考只接连续的三维 HND cache、int32 索引/长度；额外稀疏索引分支被禁用。 返回输出 tensor。 原采样验收。

原包 `sparse_attention/dual_cache_latent_fp8/problem/reference.py:12`，候选 `solution.py:40` → `run_cake_dsv4@94；_target_arch@73；_selected_workspace_bytes@72；torch.empty_like@66；seq_lens.numel@78；workspace_buffer.is_contiguous@86；torch.empty@92；workspace_buffer.numel@87；workspace_buffer.element_size@87；workspace_buffer.data_ptr@88`。

<a id="fmha-bf16"></a> <a id="acceptance-fmha-bf16"></a> **`fmha_bf16`**。Q/KV 的 BF16 存储值送到独立 FP32 softmax 参考。若提供 LSE，返回结果的对数底要按此题转换。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-bf16)

原包 `fmha/fmha_bf16/problem/reference.py:75`，候选 `solution.py:1450` → `self._fast_cache.get@1513；self._dispatch_cache.get@1557；self._plan@1602；self._workspace@1709；self._fast_entry@1814；self._raw_stream@1818；self._launch@1819；self._forward_slow@1464；self._slot_cache.get@1482；self._cnt.data_ptr@1706；self._register_slot@1824；self._ext_run@1490；self._gcache.get@1516；self._lib.fmha_is_capturing@1522；self._lib.fmha_graph_launch@1524`。

<a id="fmha-bf16-fp8"></a> <a id="acceptance-fmha-bf16-fp8"></a> **`fmha_bf16_fp8`**。Q 是 BF16，KV 采用 FP8。把 cache 的类型改对后仍需保留 bmm1 和 bmm2 缩放的位置与可选窗口。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-bf16-fp8)

原包 `fmha/fmha_bf16_fp8/problem/reference.py:75`，候选 `solution.py:274` → `self._general@393；self._mirror_for@378；self._bind_fast@392；_REPLAY@347；self._pick_scratch@373；_FMHA@379；query.dim@365；locals@392`。

<a id="fmha-fp16"></a> <a id="acceptance-fmha-fp16"></a> **`fmha_fp16`**。FP16 Q/KV 的原输入与输出类型属于这一题。可用同一页表和因果边界验证相邻请求，但误差阈值与输入位型不能照抄 BF16。 原采样验收。

原包 `fmha/fmha_fp16/problem/reference.py:75`，候选 `solution.py:33` → `self._ext.fmha_compat_context@257；_runtime._run_smallm@111；_runtime._run_hd256_context@194；_runtime._run_context@234；_build.build_compat@256；torch.empty@78；query.is_contiguous@90；out.is_contiguous@91；block_tables.is_contiguous@102；seq_lens.is_contiguous@103；runner@151；TypeError@68；key_cache.stride@96；value_cache.stride@96；query.stride@223`。

<a id="fmha-fp8"></a> <a id="acceptance-fmha-fp8"></a> **`fmha_fp8`**。全 FP8 输入，分别复原用于 QK 和 PV 的 scale。输出 buffer 与可选 LSE 各自按要求写回。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-fp8)

原包 `fmha/fmha_fp8/problem/reference.py:75`，候选 `solution.py:92` → `self._run@146；self._prepare_call@160；self._stream@146；torch.cuda.current_device@167`。

<a id="fmha-fp8-per-token-head"></a> <a id="acceptance-fmha-fp8-per-token-head"></a> **`fmha_fp8_per_token_head`**。Q/K/V 的量化因子与 token、head 对应而非全张量共用。把两 token 的 scale 交错设值，可检出 head/token 维混用；LSE 按本接口的底数检查。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-fp8-per-token-head)

原包 `fmha/fmha_fp8_per_token_head/problem/reference.py:71`，候选 `solution.py:1787` → `self._cache.get@1836；self._plan@1886；_ext.fmha_run@1881；self._cache.clear@1890；self._pf_call@1893；_ext.fmha_capture@1884；self._capture_pf@1852；q.data_ptr@1835；out.data_ptr@1835；_fastreplay@1872；h.replay@1825；gr.replay@1858；torch.cuda.is_current_stream_capturing@1883`。

<a id="fmha-mxfp8-qkv"></a> <a id="acceptance-fmha-mxfp8-qkv"></a> **`fmha_mxfp8_qkv`**。Q/K/V 各有自己的 scale 张量，沿相应逻辑 K 维按 32 展开；V 还可有独立的页表。只改变 V scale，应先观察输出而非 QK 的归一分母。 原位写指定输出，返回 None。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fmha-mxfp8-qkv)

原包 `fmha/fmha_mxfp8_qkv/problem/reference.py:120`，候选 `solution.py:213` → `_stream_handle@253；fwd@254；_extension@248；q_tensor.size@242`。

<a id="fmha-nvfp4-kv"></a> <a id="acceptance-fmha-nvfp4-kv"></a> **`fmha_nvfp4_kv`**。分别按 K 和 V 的布局解两侧 NVFP4 和 K16 scale；参考还会在指定路径将量化输入 clamp 到 ±448 并转换 E4M3。不要用 FP4 payload 的字节布局代替 V 的 stride。 原采样验收。

原包 `fmha/fmha_nvfp4_kv/problem/reference.py:106`，候选 `solution.py:33` → `self._ext.fmha_compat_context@191；torch.empty@78；runner@115；TypeError@68；lse.is_contiguous@104；t.is_contiguous@93`。

<a id="fmha-nvfp4-qkpv"></a> <a id="acceptance-fmha-nvfp4-qkpv"></a> **`fmha_nvfp4_qkpv`**。QK、概率的 pv_mode 转换、PV 是不同环节。输出写回/返回 out；该题验收含性能豁免，不提供与其他已认证结果相同的性能保证。 返回输出 tensor。 性能豁免。

原包 `fmha/fmha_nvfp4_qkpv/problem/reference.py:77`，候选 `solution.py:22` → `_runtime.minimax_h3_varlen_nvfp4_attention@35`。

<a id="mla-absorbed-fp8"></a> <a id="acceptance-mla-absorbed-fp8"></a> **`mla_absorbed_fp8`**。吸收表示的参考采用右下对齐的 causal 边界：第 i 个 query 可见 j≤K长−Q长+i。V 使用所存 K 的前 512 个分量；这一题的 LSE 原口径与按 log2 返回的 expanded 题分开。 原采样验收。

原包 `mla/mla_absorbed_fp8/problem/reference.py:83`，候选 `solution.py:96` → `ext.mla_v0_forward@198；ext.mla_v1_forward@160；_REPLAY@155；ext.mla_v1_fast_replay@179；_ext@158；_install_c_call@196`。

<a id="mla-expanded-bf16"></a> <a id="acceptance-mla-expanded-bf16"></a> **`mla_expanded_bf16`**。前向消费 expanded 的 BF16 Q/K/V 表示；用本题页表重建有效 KV，再按本接口位置写回输出及 LSE。不能传入 latent+RoPE 的 absorbed 布局。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#mla-expanded-bf16)

原包 `mla/mla_expanded_bf16/problem/reference.py:78`，候选 `solution.py:1735` → `_build_all@1789；tc_launch@1822；_pick_engine@1792；_current_stream_ptr@1773；fn@1774；_FAST.get@1784；TypeError@1800；_SYNC_CACHE.get@1851；_drv_capture@1763；query.is_contiguous@1801；key.is_contiguous@1801；value.is_contiguous@1801；out.is_contiguous@1802；query.data_ptr@1831；key.data_ptr@1831`。

<a id="mla-expanded-fp8"></a> <a id="acceptance-mla-expanded-fp8"></a> **`mla_expanded_fp8`**。expanded 表示保留各自的 FP8 输入和 bmm scale。提供 LSE 时参考将自然对数转成 log2 后写回；只比较主输出会漏掉底数差异。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#mla-expanded-fp8)

原包 `mla/mla_expanded_fp8/problem/reference.py:78`，候选 `solution.py:2082` → `_build@2114；ext.mla_launch@2134；q.reshape@2123；torch.empty@2129；o.reshape@2125；ls.reshape@2127`。

<a id="mla-nvfp4"></a> <a id="acceptance-mla-nvfp4"></a> **`mla_nvfp4`**。分块 KV 的部分输出和 LSE 需按归一化权重合并。先核 K16 的 NVFP4 解码，再核不同 KV 分片合并时是否重复乘 scale。 原采样验收。

原包 `mla/mla_nvfp4/problem/reference.py:135`，候选 `solution.py:55` → `self.runner@56`。

<a id="paged-indexed-latent-fp8"></a> <a id="acceptance-paged-indexed-latent-fp8"></a> **`paged_indexed_latent_fp8`**。核给定页表、有效长度及稀疏 top-k 长度。消费原 E4M3 值与两项标量 scale；workspace 与多 CTA 计数缓冲属于调用 ABI。 返回输出 tensor。 原采样验收。

原包 `sparse_attention/paged_indexed_latent_fp8/problem/reference.py:19`，候选 `solution.py:70` → `self._call@88；torch.empty@85`。

<a id="paged-latent-mxfp8-nvfp4"></a> <a id="acceptance-paged-latent-mxfp8-nvfp4"></a> **`paged_latent_mxfp8_nvfp4`**。主/附加 cache 各按给定索引取实际量化行，独立字节解码后用 FP32 参考。返回 out 之外还带 LSE；只交还一个 tensor 会破坏调用约定。 性能豁免。

原包 `sparse_attention/paged_latent_mxfp8_nvfp4/problem/reference.py:40`，候选 `solution.py:42` → `_fwd→_EXT.forward@40`。

[按编程问题回目录](../../README.md#by-problem)
