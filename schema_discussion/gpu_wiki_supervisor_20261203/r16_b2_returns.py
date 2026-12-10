from r16_b2_calls import *
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
import struct
def run():
    c=sql();done={i:v for i,v in settled().items() if v[3]!='r16_b2_return_members.tsv.gz'};out=[];bits=defaultdict(dict);groups=defaultdict(list);pg='programming/cuda-cpp/return-values-and-oracles.md'
    for r in c.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard,u.a ua,u.b ub,u.name un from corpus c join sites s on s.i=c.i left join units u on u.uid=s.uid where c.kind='函数返回式' order by c.blob,c.i"):
        if r['i'] in done:continue
        try:n=int(r['lo'])
        except ValueError:continue
        ss=lines(r['repo'],r['blob']);e=int(r['hi'] or n);scope=r['before'] or r['un'] or r['scope'] or Path(r['path']).name;ua=r['ua'] or max(1,n-14);ub=r['ub'] or min(len(ss),n+5)
        expr=r['statement'];m=re.search(r'\breturn\s+(.+?);',expr,re.S)
        if not m:m=re.search(r'\breturn\s+(.+?);',' '.join(ss[n-1:min(n+8,len(ss))]))
        if not m:continue
        val=flat(m[1]);why='本函数在写明的原分支返回该值或调用结果，不从一个状态值推出目标卡已经运行。';status=READ
        if r['path']=='include/cutlass/constants.h':
            head=' '.join(ss[max(0,n-7):n]);fnm=list(re.finditer(r'\b(\w+)\s*<\s*(complex\s*<\s*(?:double|float|tfloat32_t|half_t|bfloat16_t)\s*>|double|float|tfloat32_t|half_t|bfloat16_t)\s*>\s*\(\s*\)\s*\{',head))
            if not fnm:continue
            f,ty=fnm[-1].groups();ty=ty.replace(' ','');b=re.search(r'\bbits\s*=\s*(0x[\da-fA-F]+)',head)
            if ty.startswith('complex'):
                assert 'complex<' in val and f+'<' in val
                state='复数的实部沿同类型常量，虚部为零';status=ROLE
            elif b:
                hexv=b[1];work=struct.unpack('>f' if ty=='float' else '>d',int(hexv,16).to_bytes(4 if ty=='float' else 8,'big'))[0] if ty in ('float','double') else None
                state=hexv+(' = '+format(work,'.10g') if work is not None else '')
                bits[f][ty]=(state,r['repo'],r['revision'],r['path'],ua,ub)
            else:continue
            pri=pg+'#math-constant-'+f.replace('_','-');out.append((r['i'],status,pri,r['repo'],r['revision'],r['path'],r['blob'],n,e,scope,val,state,'同一固定特化的标量位型或复数实部转发与零虚部，未当作实测运算速率。'));continue
        if r['path']=='include/cutlass/relatively_equal.h':
            k='equality' if val in ('(a == b)','a == b') else 'float' if 'diff < epsilon' in val or val=='true' else 'other'
            if k!='other':
                out.append((r['i'],READ,pg+'#relative-'+k,r['repo'],r['revision'],r['path'],r['blob'],n,e,scope,val,r['control'],'实际被选原浮点阈值或布尔/整数精确相等分支。'));continue
        defs=definition_sources(r['repo'],r['blob'],ua,n,[v for v in re.findall(r'\b[A-Za-z_]\w*\b',val) if len(v)>1]);branch=r['control'];alts=[]
        if ub-ua<=300:
            for j in range(ua,min(ub,len(ss))+1):
                mm=re.search(r'\breturn\s+([^;]{1,190});',ss[j-1])
                if mm:alts.append((j,flat(mm[1])))
        if len(val)>700:continue
        k=(r['path'].split('/')[-1],scope.split(' / ')[-1].split('(')[0],val,branch,tuple((k,v) for k,v,_ in defs));groups[k].append((dict(r),n,e,repr(defs),repr(alts),scope,why))
    bodies=['[验证路径](stream-event-and-validation.md) · [Wiki 入口](../../README.md#by-problem)','<a id="relative-float"></a>','## 靠近零时绝对误差的比较边界在哪里','CUTLASS relatively_equal_float 先以 a==b 接受精确相等。其余输入中，只要一端为零或 |a|+|b| 小于 nonzero_floor，要求 |a−b| 严格小于 epsilon×nonzero_floor；普通分支则严格小于 epsilon×(|a|+|b|)。epsilon=0.125、floor=1 时，0 与 0.125 恰在边界上，判 false；0 与 0.0625 判 true。 [完整分支](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/relatively_equal.h#L57-L79)','<a id="relative-equality"></a>','## 整数应该沿用浮点误差阈值吗','该头的 bool、uint1b_t、int2b_t 等整数特化直接比较 a==b。传入非零 epsilon 不会让两个不同整数通过。[实际整数重载](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/relatively_equal.h#L84-L115)','## 固定数学常量的位型怎样检查','原实现把常量定义为固定整数位型，再解释为 float 或 double。相应的 complex<T> 特化从同精度常量取实部并把虚部构造成零。这里是静态算术身份，和 GPU 指令耗时分开。','| 常量 | FP32 | FP64 | FP16 | BF16 | TF32 | 原位型出处 |\n|---|---|---|---|---|---|---|']
    for f,vs in sorted(bits.items()):
        eg=next(iter(vs.values()));bodies[-1]+='\n| <a id="math-constant-'+f.replace('_','-')+'"></a>'+f+' | '+vs.get('float',('此批无该型原件',))[0]+' | '+vs.get('double',('此批无该型原件',))[0]+' | '+' | '.join(vs.get(ty,('本批不含标量位型',))[0] for ty in ('half_t','bfloat16_t','tfloat32_t'))+' | [固定代码]('+url(eg[1],eg[2],eg[3],eg[4],eg[5])+') |'
    ds=defaultdict(list)
    for k,xs in sorted(groups.items()):
        fn,scope,v,branch,defs=k;tag='out-'+hash_text(repr(k))[:12];pri=pg+'#'+tag;r,n,e,dd,aa,sc,why=xs[0];src=url(r['repo'],r['revision'],r['path'],n,e)
        ds[fn].append('| <a id="'+tag+'"></a>'+htmlcode(scope)+' | '+htmlcode(branch or '到达此返回位置')+' | '+htmlcode(v)+' | '+('；'.join(htmlcode(nm+'='+ex) for nm,ex in defs) or '使用本方法实参或成员')+' | [原返回]('+src+') |')
        for r,n,e,de,other,sc,why in xs:out.append((r['i'],READ,pri,r['repo'],r['revision'],r['path'],r['blob'],n,e,sc,v,repr((branch,de,other)),why))
    for fn,rs in sorted(ds.items()):bodies+=['<details>\n<summary>'+fn+'</summary>\n','| 方法/特化 | 分支 | 实际返回 | 相关局部输入 | 出处 |\n|---|---|---|---|---|\n'+'\n'.join(rs),'</details>']
    outpage(pg,'区分数值常量、比较器与库的状态返回','固定返回式有三种常见用途：给出精确数值位型、在比较器里判输入是否可接受、或将上游状态传给调用者。分别核原类型、分支和消费者。','\n\n'.join(bodies))
    patch('programming/cuda-cpp/stream-event-and-validation.md',[('r16-result-forms','### 浮点相对比较和库状态返回如何解释\n\n先读实际特化的相等、近零与一般分支；编译期常量的位型和传给上层的状态码各有不同含义。 [具体返回与误差控制](return-values-and-oracles.md)')])
    dump('r16_b2_return_members.tsv.gz','member status primary repo revision path blob first last actual_scope actual_return control_or_source_value reason',out);print(len(out),'return groups',len(groups),'constants',len(bits))
if __name__=='__main__':run()
