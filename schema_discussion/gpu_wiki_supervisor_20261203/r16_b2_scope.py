from r16_b2_core import *
CC='programming/cuda-cpp/';CP='programming/cute-cpp/';CD='programming/cute-dsl/'
pages={'conv-types':CP+'selecting-a-collective.md','conv-shape':CP+'selecting-a-collective.md','conv-execution':CC+'stream-event-and-validation.md','conv-fusion':CC+'stream-event-and-validation.md','conv-version':CP+'selecting-a-collective.md','scale-layout-pair':CP+'blockwise-scale-granularity.md','scale-schedule-static':CP+'blockwise-scale-granularity.md','scale-stage':CP+'blockwise-scale-granularity.md','lane-active':CC+'launch-and-data-movement.md','lane-api':CC+'launch-and-data-movement.md','ctad':CC+'launch-and-data-movement.md','fp-class':CC+'half-conversion.md','thrust-retag':CC+'launch-and-data-movement.md','vector-default':CC+'launch-and-data-movement.md','vector-findif':CC+'stream-event-and-validation.md','dsl-norm':CD+'copy-and-completion.md','dsl-attention':CD+'copy-and-completion.md'}
known={k:v+'#r16-'+k for k,v in pages.items()}
known.update(ctad='',**{'fp-class':'','lane-api':known['lane-active'],'vector-default':known['vector-findif']})
def run():
    origins=defaultdict(list);sections=defaultdict(list);results=[]
    for r in records('r16_scope_max1_fact_origins.tsv'):
        ss=lines(r['repo'],r['blob']);lo,hi=int(r['first']),int(r['last']);assert lo>=1 and hi<=len(ss)
        origins[r['fact']].append(r)
    allfacts={z['fact']:z for z in records('r16_scope_max1_facts.tsv')}
    for r in allfacts.values():
        k=r['fact'];src=origins[k];text=r['fixed_source_answer']+'\n\n'+r['minimal_pair_or_example']
        if k in ('ctad','fp-class','lane-api','vector-default'):
            sections[pages[k]].append(('r16-'+k,None));results.append((k,known[k],r['reader_question'],r['fixed_source_answer'],len(src)));continue
        if k in ('lane-active','vector-findif'):
            small='lane-api' if k=='lane-active' else 'vector-default';text+='\n\n'+allfacts[small]['fixed_source_answer'];src=src+origins[small]
        if k=='conv-shape':
            x=list(records('r16_scope_max2_conv.tsv'));assert len(x)==3 and '-> (11,36)' in x[2]['result']
            text+='\n\n在固定头中用 nvcc 13.1.115 编译宿主探针，给 X=(2,5,7,3)、W=(11,3,2,3)、Y=(2,3,6,11)，直接调用各 op 的 get_shape_A/B/C。以下三行列相同 X/W/Y 在隐式 GEMM 中的嵌套形状。wgrad 的 A 将输出空间及 batch 归并为 2×3×6=36。\n\n| ConvOp | A | B | C |\n|---|---|---|---|\n| fprop | ((7,5,2),3) | (11,(3,2,3)) | ((6,3,2),11) |\n| dgrad | ((6,3,2),11) | (3,(11,2,3)) | ((7,5,2),3) |\n| wgrad | (11,36) | (3,(7,5,2)) | (11,(3,2,3)) |'
        if k=='dsl-norm':
            text+='\n\n旧程序笔记给出的 cute.cluster_launch(..., dependency=current_kernel) 是历史示意，原项目的设备能力检查与实际 use_pdl 形参见下列固定实现。Hopper 主版本 9 已在此软件门限之内。'
        if k=='fp-class':
            x=list(records('r16_scope_max1_fp_matrix.tsv'));ks=list(x[0]);rowsX=[z for z in x if list(z.values())[1]=='T'];text+='\n\n| 测试输入类别 | '+ ' | '.join(ks[2:])+' |\n|'+'---|'*(len(ks)-1)+'\n'+'\n'.join('| '+ ' | '.join([list(z.values())[0],*list(z.values())[2:]])+' |' for z in rowsX)
        text+='\n\n'+' · '.join('['+x['evidence_role'].replace('[','（').replace(']','）')+']('+x['url'].replace('.git/blob','/blob')+')' for x in src)
        sections[pages[k]].append(('r16-'+k,'### '+r['reader_question']+'\n\n'+text));results.append((k,known[k],r['reader_question'],r['fixed_source_answer'],len(src)))
    for pg,ss in sections.items():patch(pg,ss)
    history=CC+'historical-techniques.md';patch(history,[('r16-pdl-origin','### 如何用真实调用核历史 PDL 示意\n\n旧笔记把 PDL 描述成 Blackwell 专用，又以内核端直接调用 Python 方法表示依赖。FlashInfer 的实际支持函数检查 CUDA 设备并接受 major≥9，LayerNorm 的宿主 launch 接收 use_pdl，消费者等到上游到达相应依赖点才开始读数据。GQA 的触发位置又在最后输出 store 之前。每种 kernel 的内存可见性、触发与等待须回到该版完整协议。 [LayerNorm 实际调用](../cute-dsl/copy-and-completion.md#r16-dsl-norm) · [GQA 的顺序](../cute-dsl/copy-and-completion.md#r16-dsl-attention) · [历史第 5–27 行](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/programmatic-dependent-launch.md?plain=1#L5-L27)')])
    dump('r16_b2_scope_facts.tsv','fact primary reader_question published_answer original_witnesses',results)
    print(len(results),sum(len(v) for v in origins.values()))
if __name__=='__main__':run()
