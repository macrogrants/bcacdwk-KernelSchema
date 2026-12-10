from r15_b_publish_core import *
from r11_a_operators import fixed
import ast
def run():
 rows0=allrows('r11_a_operators.tsv');paths={(r['batch'],r['operator']):r for r in allrows('r11_a_operator_paths.tsv')};groups=defaultdict(list)
 brief={
 'bf16_gemm':'A、B 用 BF16，参考在 FP32 沿 K 规约；alpha、可选 C 在最后转换前作用于结果。保留调用前的 C 以测试别名。',
 'bf16_nvfp4_gemm':'A 是 BF16；B 的每个字节先取低 nibble，再取高 nibble，按 K16 广播 scale。帮助函数的 swizzled 默认 True，实际参考调用显式为 False。换编码时要验证这一支。',
 'fp8_scaled_gemm':'A 的 scale 沿 K 以 128 重复；B 的 scale 在两个维度都以 128 展开。不要把 B 误当每行一个标量。',
 'fp8_mxfp4_gemm':'激活为 FP8，权重为 packed FP4。分别按本操作数的 K32 scale 解码后计算 mk,nk→mn；相同缩放长度并不令 A/B 的字节表示相同。',
 'mxfp8_gemm':'A/B 均从 FP8 和各自的 K32 scale 还原。输出写入传入的 D，须按目的 dtype 在最终步骤转换。',
 'fp8_scaled_grouped_gemm':'用 m_indptr 的相邻边界选当前 expert，空段跳过。源参考按被选的表示分别用 128 分块的 FP8 scale 或 K16 的 packed 解码帮助函数。改变 scale_major_mode 时核物理 stride。',
 'bf16_fused_moe':'两次 expert 投影各自在参考规定的位置转换成 BF16 后再参与下一步；按路由分数将同一 token 的专家输出累积回 y。',
 'fp8_mxfp4_fused_moe':'FP8 激活与 packed MXFP4 expert 权重分别解码，送入两次不同方向的投影；核每个 expert 的 scale 与路由分配相符。',
 'mxfp8_fused_moe':'MXFP8 的 scale 由编码恢复。参考要求 E8M0 字节小于 255；NaN scale 在本输入域之外。逐 expert 检查 scale 在行/K 两轴的扩展。',
 'fp8_scaled_fused_moe':'hidden-state scale 经转置后按 128 展开，两个 expert 权重的 scale 各沿两维按 128 展开。第二次投影按 score 累积，最后写回 output。',
 'nvfp4_fused_moe':'NVFP4 权重的 scale、可选每 token scale 和输出 scale 分属不同步骤；输出缓冲按原入口交还为单元素列表。将它当成普通裸 tensor 会使调用者的返回 ABI 变化。',
 'dual_cache_latent_bf16':'BF16 存储的 Q 与两份 cache 在参考中采用 FP32 运算，落 BF16 out。输入是已经选好的稀疏位置，RoPE、生成 top-k、写 cache、最终 output projection 不在这个算子边界。',
 'dual_cache_latent_fp8':'Q 和两份 cache 都要求 E4M3；query 最后维 512，head 数在 8/16/32/64/128 中选。该参考只接连续的三维 HND cache、int32 索引/长度；额外稀疏索引分支被禁用。',
 'fmha_bf16':'Q/KV 的 BF16 存储值送到独立 FP32 softmax 参考。若提供 LSE，返回结果的对数底要按此题转换。',
 'fmha_bf16_fp8':'Q 是 BF16，KV 采用 FP8。把 cache 的类型改对后仍需保留 bmm1 和 bmm2 缩放的位置与可选窗口。',
 'fmha_fp16':'FP16 Q/KV 的原输入与输出类型属于这一题。可用同一页表和因果边界验证相邻请求，但误差阈值与输入位型不能照抄 BF16。',
 'fmha_fp8':'全 FP8 输入，分别复原用于 QK 和 PV 的 scale。输出 buffer 与可选 LSE 各自按要求写回。',
 'fmha_fp8_per_token_head':'Q/K/V 的量化因子与 token、head 对应而非全张量共用。把两 token 的 scale 交错设值，可检出 head/token 维混用；LSE 按本接口的底数检查。',
 'fmha_mxfp8_qkv':'Q/K/V 各有自己的 scale 张量，沿相应逻辑 K 维按 32 展开；V 还可有独立的页表。只改变 V scale，应先观察输出而非 QK 的归一分母。',
 'fmha_nvfp4_kv':'分别按 K 和 V 的布局解两侧 NVFP4 和 K16 scale；参考还会在指定路径将量化输入 clamp 到 ±448 并转换 E4M3。不要用 FP4 payload 的字节布局代替 V 的 stride。',
 'fmha_nvfp4_qkpv':'QK、概率的 pv_mode 转换、PV 是不同环节。输出写回/返回 out；该题验收含性能豁免，不提供与其他已认证结果相同的性能保证。',
 'mla_absorbed_fp8':'吸收表示的参考采用右下对齐的 causal 边界：第 i 个 query 可见 j≤K长−Q长+i。V 使用所存 K 的前 512 个分量；这一题的 LSE 原口径与按 log2 返回的 expanded 题分开。',
 'mla_expanded_bf16':'前向消费 expanded 的 BF16 Q/K/V 表示；用本题页表重建有效 KV，再按本接口位置写回输出及 LSE。不能传入 latent+RoPE 的 absorbed 布局。',
 'mla_expanded_fp8':'expanded 表示保留各自的 FP8 输入和 bmm scale。提供 LSE 时参考将自然对数转成 log2 后写回；只比较主输出会漏掉底数差异。',
 'mla_nvfp4':'分块 KV 的部分输出和 LSE 需按归一化权重合并。先核 K16 的 NVFP4 解码，再核不同 KV 分片合并时是否重复乘 scale。',
 'paged_indexed_latent_fp8':'核给定页表、有效长度及稀疏 top-k 长度。消费原 E4M3 值与两项标量 scale；workspace 与多 CTA 计数缓冲属于调用 ABI。',
 'paged_latent_mxfp8_nvfp4':'主/附加 cache 各按给定索引取实际量化行，独立字节解码后用 FP32 参考。返回 out 之外还带 LSE；只交还一个 tensor 会破坏调用约定。',
 'gdn_decode_core_bf16_state_fp32':'单步更新卷积历史与 FP32 recurrent state，给不同 slot 放不同初值，同时验 gate、输出、下一步能读到的 state。',
 'kda_raw_prefill_state_bf16':'以未经前处理的 gate 开始，核 output 与原位更新的 initial_state；启用 checkpoint_every_n_tokens 时还应验每次保存的位置和数值。',
 'fa4_prefill':'页式 causal prefill。HND 布局，query/KV 头数整除，并以 query 在各序列内的位置形成因果边界。',
 'fa4_decode':'按每条 seq_lens、页表、head 映射和 bmm1/bmm2 scale 作单步 attention。production 采集适配器与原 seed 不是同一入口。',
 'qsa_prefill':'给定稀疏索引，先屏蔽无效项再做 softmax。原 BF16 FIT v3 验证在 eager 路径；capture/replay 还需单独复位 ticket/tbase 并复核输出。',
 'gdn_prefill':'已选 M64 kernel 的完整 64-token 块数为奇数时仍可能有无效尾块。static_tma_full_chunks 只在 T 可被 128 整除时成立；改动后必须检查 final_state。'}
 common={
 GP:('分组和量化 GEMM · 怎样验 scale 与回写','分组先确认 E 组权重怎样对应 A/D 的行。contiguous 入口用组前缀或行→expert 映射；masked 入口的每个 expert 有独立平面，有效行以 masked_m[e] 指定。例：两个 expert 容量皆为 4，masked_m=[0,2]。D 先填哨兵，参考只允许改第二组的第 0、1 行，既检查点积也检查余下六行。dense 题还要分别试 alpha、旧 C 和输出 dtype。'),
 AT:('页式注意力与 latent cache · 哪个输入决定有效位置','给两个请求分别准备长度 2 和 1，使用不同物理页并让每页 V 不同。先按各自的 block table、cu_seqlens 与 KV 长度重建有效数据，再按 head 映射、mask/sink、缩放计算 softmax。改动只落在无效页时输出应保持；改变有效 V 时主输出改变，LSE 则由 logits 决定。'),
 MO:('MoE · 如何验证多个 expert 的回写','令两个 expert 选中同一个 token，给两条路设置不同路由分数。分别计算第一投影、激活和第二投影，按权重求和；另设一个空 expert。这个小例区分累加与覆盖，也会暴露把别组权重/scale 用错的问题。'),
 RE:('GDN 与 KDA · 当前输出之外要保存什么','用两条请求和不同 initial_state，先在独立副本逐 token 递推，再核所有输出和最终 state。卷积辅助状态、slot 映射、可选 checkpoints 与最后输出属于不同对象。遇到 MTP，分别改 accepted 长度与写回 slot；遇到 prefill，另跑一个有尾块的长度。'),
 FQ:('四个 CuTe DSL 入口 · 原题、选择结果和生产测窗','四题包冻结在 2133621f，不与十月三十日的同名家族合并。用正常调用构造下面的单因素反例，核输出和持久状态；原 baseline、搜索种子和 production 采集程序各自在自己的版本和输入下作证。')}
 for i,r in enumerate(rows0,2):
  name=r['operator'];p,frag=oper(name,r['batch']).split('#');root=D.parents[1]/r['root'];ref=root/('problem/reference.py' if r['batch']=='20261030' else 'reference.py');ss=fixed(ref).decode();tree=ast.parse(ss);fn=next(x for cl in tree.body if isinstance(cl,ast.ClassDef) and cl.name=='Model' for x in cl.body if isinstance(x,ast.FunctionDef)and x.name=='forward');ret=sorted({ast.unparse(v.value) if v.value is not None else 'None' for v in ast.walk(fn) if isinstance(v,ast.Return)})
  if name=='mxfp4_gemm':groups[p].append((i,r,frag,'已在样章中核实',fn,ret));continue
  text_=brief.get(name)
  if text_ is None:
   if 'grouped_gemm' in name:
    fmt='以 BF16 A/B 直接规约' if name.startswith('bf16') else 'FP8 A × MXFP4 packed B，A/B 的缩放沿 K32 展开' if name.startswith('fp8_mxfp4') else 'A/B 都是 packed MXFP4，分别按 K32 解码 scale' if name.startswith('mxfp4') else 'A/B 均由 MXFP8 的 K32 scale 恢复'
    text_=fmt+'。'+('只写 d[e,:masked_m[e]]，未选行必须保留。' if name.endswith('masked') else '按 grouped_layout 与 use_psum_layout 选组边界/逐行映射，逐组用对应 B。')
   elif 'gdn_conv_mtp' in name:text_='卷积历史以 accepted−1 为偏移恢复，更新卷积缓存与 QKV，再进入 postconv 递推。最终状态存为 '+('BF16' if name.endswith('bf16') else 'FP32')+'；对照需要保留旧卷积槽。'
   elif 'gdn_postconv_mtp' in name:text_='输入已经过卷积。该参考筛 1–8 个有效 token、正 accepted 和正的源 slot，再按 step 只写正目标 slot；state 以 '+('BF16' if name.endswith('bf16') else 'FP32')+' 保存。'
   elif 'gdn_prefill_' in name:text_='按 cu_seqlens 的每段从 initial_state 递推，use_qk_l2norm_in_kernel 控制 Q/K 归一；返回的 final state 由 output_final_state 控制，存储精度是 '+('BF16' if name.endswith('bf16') else 'FP32')+'。'
   else:raise KeyError(name)
  groups[p].append((i,r,frag,text_,fn,ret))
 stats={};ops=[]
 for p,vv in groups.items():
  if p==MX:
   i,r,frag,*x=vv[0];ops.append((i,r['operator'],r['batch'],p+'#epilogue-oracle',p+'#dispatch',r['root']));continue
  title,opening=common[p];o=[];terms=[]
  for i,r,frag,what,fn,ret in vv:
   name=r['operator'];b=r['batch'];cfg=paths[b,name];d=p+'#'+frag;ops.append((i,name,b,d,d,r['root']));cert=r['acceptance'];grade={'certified':'同树认证','passed_sampled':'原采样验收','accepted_by_user_with_performance_waiver':'性能豁免','原包 validation':'原包验收'}.get(cert,cert)
   flags=('；有同树五窗计数。'+link(p,PR.replace('b300-mxfp4-gemm','l20d-capture-accounting')+'#'+slug(name),'窗口结构') if r['collector'] else '。')
   path_display=r['root'].split('/operators/')[-1] if '/operators/' in r['root'] else r['root'].rsplit('/',1)[-1];sourcep=path_display+'/problem/reference.py' if b=='20261030' else path_display+'/reference.py'
   bound=cfg['bound_callable'] or cfg['actual_forward_calls'];bound=bound.split(' | ')[0]
   retstr='原位写指定输出，返回 None' if ret==['None'] else '返回输出 tensor' if ret in (['out'],['output']) else '返回单元素列表' if ret==['[output]'] else ''
   o+=[region(p,frag)+' '+region(p,'acceptance-'+slug(name))+' **'+code(name)+'**。'+what+(' '+retstr+'。' if retstr and retstr not in what else '')+' '+grade+flags,
       '原包 '+code(sourcep+':'+str(fn.lineno))+'，候选 '+code(cfg['source_file'].rsplit('/',1)[-1]+':'+cfg['source_forward_line'])+' → '+code(bound)+'。']
  rev='448ab852500e244b07dff024418c27e6d097f320' if p!=FQ else '2133621fafed7bc619c3a9a890e64ee40e673d4b'
  prefix='kernel_wiki/aka-cuda-operators-20261030/operators/' if p!=FQ else 'kernel_wiki/aka-four-problems-20261019/'
  put(p,'# '+title+'\n\n'+opening+'\n\n**受众和回源。** 这是原算子包用户可用的合同摘要，人工输入可自行构造。下文参考位置相对 '+code(prefix)+'，固定树 '+code(rev)+'。原输入、原始时长和部署字段仍在原权限位置。\n\n'+'\n\n'.join(o)+'\n\n'+link(p,'README.md#by-problem','按编程问题回目录'))
 dump('r15_b_release_operators.tsv','R11_line operator batch primary caller source_root',ops)
if __name__=='__main__':run()
