import re,csv,ast,collections,copy,io
from opt09_b_trace_sources import original,trace,D,W,P,F

def clean(s):
    return ' '.join(s.split()).replace('|','&#124;').replace('<','&lt;').replace('>','&gt;')

def call(n):
    args=copy.deepcopy(n.args)
    if args.args and args.args[0].arg=='self':args.args.pop(0)
    for a in ast.walk(args):
        if isinstance(a,ast.arg):a.annotation=None
    return n.name+'('+ast.unparse(args)+')'

def note(s,api,n):
    name=n.name; key=s['name']
    if name in ('rmsnorm_quant','fused_add_rmsnorm_quant'):
        fused=name.startswith('fused')
        return ('先计算 input + residual 并写回 residual。' if fused else '')+'调用者将 out 预分配为与 input 同形的 FP8 张量，初始化样本使用 torch.float8_e4m3fn。CUDA 分支按 out.dtype 派发到编入的 E4M3/E5M2，CuTe DSL 路径的存储为 E4M3。按行做 RMSNorm、乘 weight、除以 scale[0] 后写入 out，函数返回 None。该份 JSON 的 out.dtype 标签是 bfloat16，不能据此分配量化目的缓冲。'
    if api.startswith('flashinfer.rope.apply_'):
        a=('传入每 token 的 pos_ids。' if 'pos_ids' in name else '用 indptr 划分 ragged 序列，再加该序列的 offsets。') if 'cache' not in name else 'positions 选取 cos/sin 缓存行，head_size 将展平的 Q/K 按头拆开。'
        if 'llama31' in name:a+='Llama 3.1 的频带过渡还取 low_freq_factor、high_freq_factor、old_context_len。'
        elif 'cache' not in name:a+='普通 RoPE 的旋转频率取 rope_scale 和 rope_theta。'
        return a+('写回传入的 Q 与 K，Python 返回 None。' if 'inplace' in name else '返回旋转后的 Q、K 两个张量。')
    if name=='merge_state_in_place':return 'mask 可省略，或传入按位置的 bool 向量。只更新 mask 为真的 v、s，v_other、s_other 用作合并来源。Python 返回 None。'
    if name=='softmax':return '逐行计算 softmax(logits[i] / temperature[i])，省略温度用 1。返回同形 FP32 概率。相同 logits=[0,2] 两行分别取温度 1、2，第二列概率约为 0.880797、0.731059。'
    if api.startswith('flashinfer.sampling.') and 'sampling' in name and 'speculative' not in name:
        out='未给 indices 时返回样本 ID 为 int32，给出 int32/int64 的 indices 时输出沿用其 dtype。'
        if any(a.arg=='return_valid' for a in n.args.args):out+='return_valid=True 另返回 bool 有效标志。'
        if 'top_k_top_p' in name:out='filter_apply_order 默认为 top_k_first，先按 K 过滤再做 nucleus 采样，joint 使用联合过滤。'+out
        return out
    if s['op_type']=='moe':
        rules={'default':(0,'全体 logits 做 softmax，再取 TopK，保留全体归一化后的选中权重。'),'renormalize_naive':(4,'全体先 softmax，再取 TopK 并用入选权重之和重新归一。'),'renormalize':(1,'先对 logits 取 TopK，只在入选集合上算 softmax。'),'topk':(5,'直接对 logits 取 TopK，这份参考样例给各入选专家相等权重。'),'ds':(2,'先 sigmoid，再用 bias 后的分数选组、在入选组内选专家，以入选专家的无偏 sigmoid 分数构成路由权重。'),'llama4':(3,'先选 Top1，再取该 expert 的 sigmoid 权重。')}
        route=key.split('block_scale_')[1].split('_routing_')[0]
        v,rule=rules[route]
        fmt='FP4 入口返回张量列表，快照的 output 是结果字段。' if '_fp4_' in name else 'FP8 入口在 do_finalize=True 时返回 result[0] 张量，False 时保留结果列表。'
        return 'routing_method_type='+str(v)+'。'+rule+'本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。'+fmt
    if name=='run' and 'return_lse' in {a.arg for a in n.args.args+n.args.kwonlyargs}:return '先完成 plan 的索引与布局设置，再调用 wrapper.run。return_lse=False 返回注意力输出，为 True 时返回 (output, lse)。'
    if name in ('gemma_fused_add_rmsnorm','fused_add_rmsnorm'):return '原位累加 residual，再把归一化结果写回 input，Python 返回 None。'
    if name=='mm_fp8':return '可传 out 指定输出缓冲；返回该结果张量。'
    if name=='chunk_gated_delta_rule':return 'output_final_state=False 只返回 output，开启后同时返回 output_state。'
    if name=='gated_delta_rule_decode':return '返回 (output, state)，第二项是写回后的 state。'
    if name=='gated_delta_rule_mtp':return '返回 (output, initial_state)。这一修订的 disable_state_update=None 默认按 True 处理，保留原状态；显式传 False 才写回，负的 output_state_indices 跳过对应样本的写回。'
    if name=='nvfp4_quantize':return '默认返回 (a_fp4, a_sf)。开启 per_token_activation 时还返回 per_token_scale。'
    if name in ('xqa','xqa_mla','concat_mla_k','append_paged_kv_cache'):return '写入调用者提供的 '+{'concat_mla_k':'k','append_paged_kv_cache':'paged_kv_cache'}.get(name,'output')+'，Python 返回 None。'
    return ''

def scalar(s,name,entry,api,n):
    if api.startswith('flashinfer.sampling.') and name in ('min_p','top_p','top_k','temperature'):
        kind='int，张量转 int32' if name=='top_k' else 'float，张量转 float32'
        return f'共享 {kind}，也可传 (batch_size,) 逐行阈值' if name!='temperature' else '共享 float 或逐行 (batch_size,) 张量，张量转 float32'
    if n.name.endswith('rmsnorm_quant') and name=='scale':return '全张量共用一个值，0-D 或 (1,) 正规化为同设备、连续的 (1,) float32。Python float 兼容但已弃用'
    if name in ('bmm1_scale','bmm2_scale'):
        if n.name.startswith('trtllm'):return 'TRTLLM-GEN 接受 FP32 设备张量或 float。CuteDSL/XQA 后端取 float，SM120/121 sparse v32/GLM 的 bmm2_scale 固定 1.0'
        if '_mla' in n.name:return '静态 float 或 FP8 路径的动态 FP32 设备张量。张量传递的是全局乘数'
        return 'float 或 FP32 设备张量，作为该次矩阵乘的全局乘数'
    for a in n.args.args+n.args.kwonlyargs:
        if a.arg==name and a.annotation:return '调用形参 '+ast.unparse(a.annotation).replace('torch.','')
    if name=='sm_scale':return 'plan 阶段的 float 缩放系数'
    return '此快照未记录 shape'

def render(r):
    s,api,n,f=original(r); anchor=r['anchor']
    key=s['name']+('（CUDA Graph）' if 'cudagraph' in r['src_json'] else '')
    # Keep snapshot identifier explicit. Name actual Python entry adjacent to the heading.
    lines=[f'<a id="fi-trace-{anchor}"></a>','',f'## {key}','','固定入口 `'+api+'`（FlashInfer 0cb2bc9b）。'+note(s,api,n)]
    # Compact argument list across lines for wide backend signatures.
    args=call(n); args=args[:args.index('(')+1]+'\n    '+args[args.index('(')+1:-1]+',\n)' if len(args)>145 else args
    if '\n' in args:
        from textwrap import wrap
        parts=args.splitlines();args=parts[0]+'\n'+'\n'.join('    '+line for line in wrap(parts[1].strip(),width=95,break_long_words=False,break_on_hyphens=False))+'\n)'
    ret=ast.unparse(n.returns).replace('torch.','') if n.returns else ''
    lines+=['','```python','def '+args+':','    ...','```','']
    if not note(s,api,n):lines+=['该工况记录 '+clean(s['description'])+'','']
    if ret:lines+=['声明返回 `'+ret+'`。','']
    axes=[]
    for k,v in s['axes'].items():
        a=k+'='+str(v['value']) if 'value' in v else k+(' 固定（未记值）' if v['type']=='const' else ' 可变')
        if v.get('description'):a+='（'+clean(v['description']).rstrip('.')+'）'
        axes.append(a)
    lines+=['快照轴为 '+'，'.join(axes)+'。'+(' 约束为 '+'、'.join('`'+x+'`' for x in s.get('constraints',[]))+'。' if s.get('constraints') else ''),'','| 角色 | 字段 | 本例 shape、dtype 与含义 |','| --- | --- | --- |']
    for role in ('inputs','outputs'):
        for k,v in s[role].items():
            t='['+', '.join(v['shape'])+']' if v['shape'] is not None else 'shape:null'
            d=scalar(s,k,v,api,n) if v['shape'] is None or (api.startswith('flashinfer.sampling.') and k in ('top_k','min_p','top_p','temperature')) else ''
            if n.name.endswith('rmsnorm_quant') and k=='out':d='快照标签。调用时写入预分配的 FP8 out'
            bits=[t,v['dtype']]+(['快照可省'] if v.get('optional') else [])+([clean(v['description'])] if v.get('description') else [])+([d] if d else [])
            lines+=['| '+('输入' if role=='inputs' else '输出')+' | '+k+' | '+' · '.join(bits)+' |']
    return '\n'.join(lines).strip()+'\n\n', [r['wiki'],anchor,api,f.relative_to(F).as_posix(),n.lineno,n.end_lineno,len(s['inputs']),len(s['outputs']),','.join(k for k,v in s['inputs'].items() if v['shape'] is None)]
outputs=collections.defaultdict(dict); evidence=[]
for r in trace:
    block,ev=render(r);outputs[r['wiki']][r['anchor']]=block;evidence.append(ev)
for root in [W,P]:
    for rel,sections in outputs.items():
        p=root/rel;s=p.read_text()
        parts=re.split(r'(?=^<a id="|^## 相关条目)',s,flags=re.M);seen=set()
        for i,part in enumerate(parts):
            m=re.match(r'<a id="fi-trace-([^"]+)"></a>',part)
            if m:parts[i]=sections[m[1]];seen.add(m[1])
        assert seen==sections.keys()
        s=''.join(parts)
        if 'E50025-' in rel and '普通与 Llama 3.1 RoPE、logits/probs' not in s:s=s.replace('调用设备库前把','普通与 Llama 3.1 RoPE、logits/probs 采样、FP4/FP8 量化在下文按实际 FlashInfer 入口与样本形状列出。\n\n调用设备库前把')
        p.write_text(s)
    p=root/'programming/cuda-cpp/README.md';s=p.read_text();s=s.replace('核具体 API 的 shape、stride、capacity、累加类型、stream 与 status。','查普通与 Llama 3.1 RoPE（原位或新张量）、TopK/TopP/min_p 采样、FP4/FP8 量化的 API、参数、返回与样本形状。');p.write_text(s)
with (D/'opt09_b_trace_coverage.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('page anchor api source first last n_inputs n_outputs shape_null_inputs'.split());w.writerows(evidence)
