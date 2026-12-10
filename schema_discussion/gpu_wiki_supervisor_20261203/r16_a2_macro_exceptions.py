from r16_a2_core import *
from r16_a2_python_guards import code,flat,gate_context
from r16_a2_footprints import Visitor
from r16_a2_projection_tail import norms,api_class,scoped,ownchildren
import ast,html
def run():
    result=[];proof=[];pub=defaultdict(dict)
    for r in rows('r16_a2_projection_unmatched.tsv.gz'):
        assert r['axis']=='R11';tb,phys=ast.literal_eval(r['key']);p=r['path'];rp=r['repo'];rv=r['rev'];bl,ls=original(rp,rv,p);assert bl==r['blob']
        k=r['kind'];sub=r['subject'];ns=ast.literal_eval(r['locs']);sites=[];status='read';dest=api_class(p,k,sub)
        for n in ns:
            a=b=n;line=ls[n-1].strip();scope='';meaning='';value=''
            if k=='枚举接口' and p.endswith('flashinfer_moe_api.md'):
                assert 'enum' in line.lower();status='catalog';meaning='该词来自 MoE API 设计意见中的自然语言，未构成 C++/Python enum 声明。'
            elif p.endswith('.py'):
                tr=ast.parse('\n'.join(ls));v=Visitor();v.visit(tr)
                if k=='运行前提':
                    nd=next(z for z in ast.walk(tr) if isinstance(z,ast.If) and z.lineno==n);src=flat(nd.test);body=nd.body[0];value=flat(body) if not isinstance(body,(ast.If,ast.For)) else flat(body.test);scope=scoped(nd,v);guard=' ∧ '.join(gate_context(nd,v));meaning='若 '+src+'，'+value;line=src;b=nd.test.end_lineno
                    if 'ladder.py' in p:status='catalog'
                else:
                    nd=next(z for z in ast.walk(tr) if isinstance(z,ast.FunctionDef) and z.lineno==n and z.name==sub);scope=scoped(nd,v);body=ownchildren(nd,v);rt=[flat(z.value) if z.value else 'None' for z in body if isinstance(z,ast.Return)];op=[flat(z) for z in body if isinstance(z,ast.Call)];line=nd.name+'('+flat(nd.args)+')';b=nd.end_lineno;value='；'.join(rt) if rt else '；'.join(op);meaning='此包装返回 '+value if rt else '该函数执行 '+value
            elif k=='绑定':
                assert norms(sub) in norms(line);value=line.split('=')[-1].strip(' ;'+chr(92));scope=sub.split('=')[0].strip();meaning='该 constexpr 将 '+scope+' 绑定到 '+value+'，单位和消费者仍沿本特化。'
            elif k=='编译门禁':
                assert norms(sub) in norms(line) and 'static_assert' in line;meaning='该实例要求 '+sub+'。MXFP4 的 32 与 NVFP4 的 16 以及 SFA、SFB 各自的 float_ue4m3_t/shape 是独立门槛。' if 'ScaleGranularity' in sub or 'ElementSF' in sub else '该实例要求 QK 和 VO 的 head dimension 相等。'
            else:
                assert sub in line,(p,n,sub,line)
                while a>1 and ls[a-2].rstrip().endswith(chr(92)):a-=1
                while b<len(ls) and ls[b-1].rstrip().endswith(chr(92)):b+=1
                macro=re.match(r'\s*#\s*define\s+(\w+)',ls[a-1]);scope=macro[1] if macro else ''
                if sub=='__VA_ARGS__':
                    assert macro and '__VA_ARGS__' in line
                    start=max(a-1,n-6)
                    local=ls[start:n];bind=[x.strip().strip(chr(92)).strip() for x in local if re.search(r'constexpr|\busing\b|\bcase\b|\bif\s*\(|\belse\b',x)]
                    meaning='宏 '+scope+' 在此分支调用传入 callable 并返回其结果。';value='；'.join(bind)
                    if not value:value='宏参数从 '+ls[a-1].strip().strip(chr(92))+' 传入'
                elif sub=='__CUDA_ALIGN__':
                    meaning='CUDA 头以该宏附加对齐要求，在所列类型/宏处按参数字节数控制表示，和运行时指针是否对齐分开。'
                elif sub=='__float2half':meaning='将给定单精度表达式转换成 half，常量、零填充、每 lane 输入和溢出区间按实际位置区别。'
                elif sub=='__shfl_sync':meaning='用显式 active mask 和 source lane 做 warp 内取值，保留每一处实参，不跨 warp 归约。'
                elif sub in ('cudaGetErrorName','nvrtcGetErrorString'):meaning='将已有错误码转为对应库的诊断文字，不创建错误或同步 GPU。'
                elif sub=='cudaFuncGetAttributes':meaning='取得给定模板实例的 kernel 属性；宏的类型、tile 及条件决定被查询的函数。'
                elif sub=='cute::get':meaning='对宏实参 TUPLE 取编译期 I，第一个宏产生局部变量，赋值宏写入已有 VAR。'
                elif sub in ('cute::block','cute::print'):meaning='控制调试输出的块选择/文本，单个打印不构成设备时序。';status='catalog'
                else:meaning='该实参构造固定的 CuTe 整数值，具体类型、宽度和消费按原宏。'
            sites.append((a,b,n,line,scope,value,meaning,digest('\n'.join(ls[a-1:b]))))
        ad=''
        if status=='read':
            sg=digest(repr((dest,k,sub,[(s[3],s[4],s[5],s[6]) for s in sites])))[:15];anc='macro-source-'+sg;ad=dest+'#'+anc
            if anc not in pub[dest]:
                sections=['<a id="'+anc+'"></a>'+code(sub)];branches=[];refs=[]
                for a,b,n,l,sc,value,meaning,sha in sites:
                    exp=l.strip(chr(92)).strip();branches.append(code(exp)+(' → '+code(value) if value else '')+('（'+code(sc)+'）' if sc else ''));refs.append('[L'+str(n)+']('+ref(rp,rv,p,a,b)+')')
                pub[dest][anc]='| '+sections[0]+' | '+'<br>'.join(branches)+' | '+html.escape(sites[0][6]).replace('|','&#124;')+' | '+' · '.join(refs)+' |'
        result.append((tb,phys,status,ad,sites[0][6]));proof.append((tb,phys,rp,rv,p,bl,sub,r['locs'],json.dumps(sites,ensure_ascii=False),status,ad))
    for p,rs in pub.items():
        text='先打开宏定义和对应的分支；实参占位符有时是返回的 callable，也可能只是作者的设计词。CUDA 对齐、精度转换和编译断言需按原输入读。\n\n| 需求 | 源表达式与所属分支 | 行为 | 原函数或宏 |\n|---|---|---|---|\n'+'\n'.join(rs.values())
        wiki_section(p,'macro-forwarders-and-limited-forms','宏展开、类型绑定和前端包装各自消费什么？',text)
    assert len(result)==124;save('r16_a2_R11_macro_exceptions.tsv.gz','table physical status primary reason',result);save('r16_a2_R11_macro_exception_evidence.tsv.gz','table physical repo revision path blob subject locations all_spans status primary',proof);print(len(result))
if __name__=='__main__':run()
