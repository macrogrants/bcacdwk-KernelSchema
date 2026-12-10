"""Resolve R11 field projections against exact JSON objects, distinguishing immutable axes from runtime tensors."""
from r16_a2_core import *
from collections import defaultdict
import html
def field_value(x):
    out=[]
    if 'type' in x:out.append('固定' if x['type']=='const' else '可变' if x['type']=='var' else str(x['type']))
    if 'value' in x:out.append(str(x['value']))
    if 'shape' in x:out.append('['+', '.join(str(a) for a in (x['shape'] or []))+']' if x['shape'] is not None else '原 shape=null')
    if 'dtype' in x:out.append(str(x['dtype']))
    if 'optional' in x:out.append('可省略' if x['optional'] else '必需')
    if 'param' in x:out.append('源参数='+str(x['param']))
    if 'description' in x:out.append(str(x['description']).strip())
    assert not set(x)-{'type','value','shape','dtype','optional','param','description'},x
    return ' · '.join(out)
def main():
    items=[dict(r,subject=r['exact_subject']) for r in rows('r16_b2_R11_input.tsv.gz') if r['owner']=='A' and r['original_kind']=='结构化 API 参数'];g=defaultdict(list)
    for r in items:g[r['path']].append(r)
    packs=defaultdict(lambda:defaultdict(list));ret=[];extra=[]
    techtopics={'sampling':('stream-event-and-validation','采样及索引'),'rope':('attention-cache-contracts','RoPE 与缓存'),'moe':('moe-routing-and-combine','专家路由/量化权重'),'gdn':('recurrent-state-contracts','递归状态'),'quantization':('grouped-and-quantized-gemm','块量化'),'rmsnorm':('vector-copy-tail','归一化与激活'),'layernorm':('vector-copy-tail','归一化与激活'),'activation':('vector-copy-tail','归一化与激活')}
    for p,allq in sorted(g.items()):
        sample=allq[0];repo=sample['repo'];rev=sample['revision'];b,ls=original(repo,rev,p);doc=json.loads('\n'.join(ls));assert all(z['blob']==b for z in allq)
        op=doc['op_type'];topic,title=techtopics.get(op,('grouped-and-quantized-gemm','矩阵乘') if op.startswith('gemm') else ('attention-cache-contracts','注意力与缓存'));pg='programming/cuda-cpp/'+topic+'.md'
        ana='fi-trace-'+tag(doc['name'])+('-cudagraph' if 'cudagraph' in p else '');ad=pg+'#'+ana;sym={}
        for t in ('axes','inputs','outputs'):
            for k,v in doc[t].items():sym[t+'/'+k]=v
        # Constraints, literals and optional fields form one named case, never independent products across cases.
        constraints=doc.get('constraints',[]);refsrc=doc.get('reference');init=doc.get('init')
        texts=['<a id="'+ana+'"></a>','','**'+html.escape(doc['name'])+'**','']
        axisitems=[]
        for k,v in doc['axes'].items():axisitems.append(k+'='+field_value(v))
        texts+=['该原件的轴为 '+html.escape('；'.join(axisitems))+('。约束为 '+html.escape('；'.join(map(str,constraints))) if constraints else '')+'。','']
        tab=[]
        for ty,zh in [('inputs','输入'),('outputs','输出')]:
            # Combine names only where they have the same full shape, dtype, optionality, description and param.
            vals=defaultdict(list)
            for k,v in doc[ty].items():vals[json.dumps(v,ensure_ascii=False,sort_keys=True)].append(k)
            for val,fields in vals.items():
                t=field_value(json.loads(val));tab.append('| '+zh+' | '+html.escape('、'.join(fields)).replace('|','&#124;')+' | '+html.escape(t).replace('|','&#124;')+' |')
        texts+=['| 角色 | 实际字段 | dtype、形状及附带含义 |','|---|---|---|',*tab,'']
        flags=('附 reference' if refsrc else '未附 reference')+'、'+('附 init' if init else '未附 init')
        texts+=[flags+'。同一输入名在另一 case 另取其轴和可选性。 [定版 JSON]('+ref(repo,rev,p,0)+')','']
        packs[pg][op].append('\n'.join(texts))
        for z in allq:
            key=z['subject'];assert key in sym,key
            actual=sym[key];ret.append((z['table'],z['physical'],'read',ad,'固定 JSON 的 '+key+' 逐值比对：'+field_value(actual),repo,rev,p,b,digest(json.dumps(actual,ensure_ascii=False,sort_keys=True)),key))
        if {'batch_size','batch_size_plus_1'}<=set(doc['axes']) and 'batch_size_plus_1 == batch_size + 1' in constraints:extra.append((doc['name'],'batch_size=2','batch_size_plus_1=3',ad))
    for pg,bykind in packs.items():
        intro='先找实际 routine、输入/输出，再区分固定轴和变长轴。比如当约束为 batch_size_plus_1=batch_size+1 时，batch_size=2 对应长度 3 的前缀索引；它不是 3 个 batch。输出 tensor、就地修改的输入、可选值和量化 scale 分别核。下面是固定工程保存的 trace-schema，不凭“verified”标签推断本次 GPU 已执行。'
        for k,cases in sorted(bykind.items()):intro+='\n\n<details>\n<summary>'+k+' · '+str(len(cases))+' 个实际配置</summary>\n\n'+'\n'.join(cases)+'\n</details>'
        wiki_section(pg,'flashinfer-operand-schemas','怎样从 FlashInfer 固定调用描述配准输入轴、类型和输出？',intro)
    save('r16_a2_R11_json.tsv.gz','table physical status primary reason repo revision path blob field_sha256 original_field',ret)
    save('r16_a2_R11_json_checks.tsv','case example_input expected primary',extra)
    print(len(g),'schemas',len(ret),'fields')
if __name__=='__main__':main()
