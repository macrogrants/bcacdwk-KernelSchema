"""Read template argument lists without parsing file names as dispatch. Check actual forwarding bodies and build guards."""
import sqlite3,html
from r16_a2_core import *
from r16_a2_db import DB
from r16_b2_sites import clean
from r16_b2_compact_bindings import trienode
from r16_b2_templates import definitions
def args_from(text,what):
    tail=what.split('::')[-1]
    if not re.fullmatch(r'[A-Za-z_]\w*',tail):return None
    m=re.search(r'(?<![\w])'+re.escape(tail)+r'\s*<',text)
    if not m:return None
    dep=1;depth=0;values=[];buf='';i=m.end();j=i;quote=''
    while j<len(text) and j-i<4000:
        ch=text[j]
        if quote:
            buf+=ch
            if ch==quote and text[j-1]!='\\':quote=''
        elif ch in ('"',"'"):quote=ch;buf+=ch
        elif ch in '([{':depth+=1;buf+=ch
        elif ch in ')]}':depth-=1;buf+=ch
        elif ch=='<' and depth==0:dep+=1;buf+=ch
        elif ch=='>' and depth==0:
            dep-=1
            if not dep:values.append(' '.join(buf.split()));return (m.start(),j,tuple(values))
            buf+=ch
        elif ch==',' and dep==1 and depth==0:values.append(' '.join(buf.split()));buf=''
        else:buf+=ch
        j+=1
    return None
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;seen=defaultdict(list);active={};d=[]
    for z in c.execute("select h.*,s.before,s.control,s.lexical_guard,s.statement,s.statement_type,u.a ua,u.b ub,u.name un,u.bodyhash from h join sites s using(i) left join units u using(uid) where h.kind in ('显式特化参数','模板选取/显式参数','具名类型关系') order by repo,path,lo"):
        r=dict(z);token=r['phrase'].partition('；')[0].partition(' ← ')[0].strip();sym=token.split('::')[-1]
        if not re.fullmatch(r'[A-Za-z_]\w*',sym):continue
        key=(r['repo'],r['path'],r['blob'])
        if key not in active:active[key]=c.execute('select raw from sources where repo=? and path=? and blob=?',key).fetchone()[0].splitlines()
        ls=active[key];n=r['lo'];s='\n'.join(ls[n-1:min(len(ls),int(r['hi'] or n)+17)]);hit=args_from(s,sym)
        if not hit or hit[0]>len(ls[n-1])+4:continue
        off,end,av=hit;hi=n+s.count('\n',0,end);full=s[off:end+1];guard=' ∧ '.join(g for g in (r['lexical_guard'],r['control']) if g);own=r['before'] or r['un'] or r['scope'] or sym
        if len(guard)>650 or sum(map(len,av))>850:continue
        ss='\n'.join(ls[max(0,n-3):min(len(ls),hi+6)]);isdef=bool(re.search(r'template\s*<>\s*(?:\w+\s+){0,3}'+re.escape(sym)+r'\s*<',ss))
        if sym in ('run_mha_fwd_','run_mha_bwd_','run_mha_fwd_splitkv_dispatch') and r['path'].startswith(('csrc/flash_attn/','third_party/','hopper/')):
            if len(av)==3:desc='按固定形参顺序读取元素类型 T、head dimension 和 Is_causal；选择 split 还要经过正常入口的 num_splits/force_split_kernel 分支。'
            else:desc='此父版本的显式槽数与老式三槽不同；保留它的架构/数据类型、维度和其他开关顺序，不能按旧版三槽位置套用。'
            op='attention';dest='programming/cuda-cpp/attention-and-gemm-dispatch.md'
        elif sym.startswith(('run_mha_','run_flash_','run_attention','run_fmha_')):
            desc='调用者传入这一组模板槽，具体头维/因果/分片等由本版语义和对应 launcher 决定。只比较同一方向、类型和实际调用参数。';op='attention';dest='programming/cuda-cpp/attention-and-gemm-dispatch.md'
        elif re.search(r'Gemm|Cutlass|GEMM|Mma|MMA|Moe|MOE|Epilogue',sym):
            desc='区分显式实例化所选模板、实际 runtime 分派与设备执行。替换一项 dtype、tile、scale 或 epilogue 会选择不同类型；原 guard 可能使其根本不进入构建。';op='gemm';dest='programming/cute-cpp/selecting-a-collective.md'
        elif sym in ('Int','Shape','Layout','Stride','tuple','Tensor','Step','array','Array','integral_constant'):
            desc='按所列类型/整数在编译期确定形状、布局、常量或容器参数。声明不等于分配设备存储；在后续构建、取值或调用处才使用。';op='layout';dest='programming/cute-cpp/layout-and-pipelines.md'
        elif sym.startswith(('nccl','NCCL','gin')):
            desc='NCCL 原生模板在该调用或类型位置选用列出的数据/后端参数。它是静态配置，实际 communicator、连接/注册成功与错误回传仍各有条件。';op='comm';dest='programming/cuda-cpp/launch-and-data-movement.md'
        else:
            desc='这是原函数/类型在该位置写出的显式实参，不把其位置当作输入精度或硬件支持的默认值；按完整声明和实际调用区分。';op='other';dest='programming/cuda-cpp/sm-specific-library-preconditions.md'
        direct='';after=s[end+1:]
        if isdef:
            body=after.split('{',1)
            if len(body)==2:
                m=re.search(r'\b((?:\w+::)*\w+)\s*<\s*([^;{}]{1,290}?)\s*>\s*\(([^;{}]{1,170})\)\s*;',body[1])
                if m:direct=m[1]+'<'+m[2]+'>('+m[3]+')'
        # Registration vs value-producing application; preserve dependent values which are not fixed scalars.
        role='具名特化的转发体' if direct else '显式模板定义' if isdef else '显式实例化' if re.search(r'\btemplate\s+(?:class|struct|void)',ls[n-1]) else '原调用或类型构造'
        grouped=(dest,op,sym,av,direct,guard,role);seen[grouped].append((r,own,hi,desc,full))
    docs=defaultdict(lambda:defaultdict(list));out=[];proof=[]
    for group,ls in sorted(seen.items(),key=lambda v:repr(v[0])):
        pg,bcat,nm,av,delegate,guard,role=group;name='template-choice-'+digest(repr(group))[:13];adr=pg+'#'+name
        r,scope,hi,desc,s=ls[0];dom=defaultdict(set)
        for x,owner,h,_,_ in ls:dom[x['repo'].split('/')[-1]+'@'+x['revision'][:8]].add(Path(x['path']).name+':'+str(x['lo']))
        wh='；'.join(html.escape(k)+' '+html.escape(trienode(v)) for k,v in sorted(dom.items()))
        display='、'.join(html.escape(t).replace('|','&#124;') for t in av);tr=' → '+html.escape(delegate).replace('|','&#124;') if delegate else ''
        line='| <a id="'+name+'"></a>'+display+' | '+html.escape(guard or '该源作用域')+' | '+role+tr+' | '+wh+' [原段]('+ref(r['repo'],r['revision'],r['path'],r['lo'],hi)+') |'
        docs[pg][nm,desc].append(line)
        for x,owner,h,_,val in ls:out.append((x['i'],READ,adr,role+'：原参数次序、守卫和可见下游已复读；显式实例化不等于实机可用。',x['repo'],x['revision'],x['path'],x['blob'],x['lo'],h,digest(val)));proof.append((x['i'],adr,nm,json.dumps(av),guard,owner,delegate,role,x['bodyhash']))
    for pg,groups in docs.items():
        body='改变模板实参会影响静态类型或选择的函数；同一组实参被生成器重复写入多个源文件时，只能据条件相同的源位置共读。下表保留槽次序与明确委托的实际 launcher，按具名模板查找。'
        for (nm,desc),ls in sorted(groups.items()):body+='\n\n<details>\n<summary>'+html.escape(nm)+' · '+str(len(ls))+' 种输入/路径</summary>\n\n'+desc+'\n\n| 显式实参（原顺序） | 编译/调用条件 | 发生的动作 | 固定范围 |\n|---|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
        wiki_section(pg,'actual-template-specializations','怎样区分原生模板实例化与正常入口选中的实际调用？',body)
    save('r16_a2_template_members.tsv.gz','member status primary reason repo revision path blob lo hi source_sha256',out)
    save('r16_a2_template_evidence.tsv.gz','member primary symbol actual_arguments gate qualification delegate role scope_sha256',proof);print(len(out),len(seen))
if __name__=='__main__':run()
