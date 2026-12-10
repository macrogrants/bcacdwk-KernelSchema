"""Keep mathematical predicates and actual test oracles separate from fixture registration."""
from r16_b2_calls import *
from r16_b2_guard import condition
from r16_b2_progress import settled
lowcheck=re.compile(r'^(?:assert|assert_(?:equal|almost_equal)|EXPECT_[A-Z_]+|ASSERT_[A-Z_]+|CUTE_STATIC_ASSERT(?:_V)?|CUDAX_(?:CHECK|REQUIRE)|_CCCL_ASSERT|REQUIRE|CHECK|static_assert)$')
stdpaths=re.compile(r'(?:^|/)(?:libcudacxx/(?:test/libcudacxx/(?:std|libcxx)|include/cuda/std)|thrust/testing/(?:tuple|pair|functional|logical|complex)(?:[._/]|$))')
specials=re.compile(r'(?:\bcuda::(?!std::)|thrust::device_|device_vector|\bdevice_ptr|atomic|memory_order|__CUDA_ARCH__|NV_IF_TARGET|_CCCL_HAS_[A-Z]*F[P0-9]|__half|__nv_|__shfl|__syncthreads|grid|warp|\bstream\b|\bkernel\b|\bCUB\b|trivially_relocatable)',re.I)
pg='programming/cuda-cpp/validation-predicates-and-expected-results.md'
def extract_near(ls,ln,lo,hi,expr,known_acts):
    # Definitions establishing the tested values; only include lexical candidates. A loop or conditional is preserved in the native context.
    ids=set(re.findall(r'\b[A-Za-z_]\w*\b',expr));avoid={'std','cuda','cutlass','thrust','true','false','void','int','double','float','value','type','size','begin','end','const','typename','decltype','is_same','numeric_limits','return'}
    defs=[];calls=[];lo=max(lo,ln-95,1)
    for j in range(lo,ln):
        text=flat(ls[j-1]);s=text.split('//',1)[0].strip()
        if not s:continue
        relevant=[v for v in ids-avoid if re.search(r'(?<![\w.:])'+re.escape(v)+r'\b',s)]
        if relevant and re.search(r'(?<![=!<>])=(?!=)|\b(?:using|auto|const|constexpr)\b|[\w>]+\s+[*& ]*\w+\s*[({]|\[[^]]+\]\s*=',s) and not re.match(r'(?:static_assert|assert\s*\(|EXPECT_|ASSERT_)',s):
            defs.append((j,s))
        if re.search(r'\b(?:thrust|cub|cuda)::\w+\s*(?:<[^;]*?>)?\s*\(|\b(?:testbed\.|Test(?:All|Small)\w*<|cuda[A-Z]\w+\s*\()',s) and relevant:calls.append((j,s))
    return defs[-12:],calls[-6:]
def make():
    c=sql();done=settled();groups=defaultdict(list);out=[];skip=Counter()
    cq="select c.*,s.statement,s.before,s.control,s.lexical_guard,u.a ua,u.b ub,u.bodyhash hash,s.test from corpus c join sites s on c.i=s.i left join units u on u.uid=s.uid where c.kind in ('C++ 调用的实参','测试/运行检验片段','compile assertion','Python 测试谓词') order by c.blob,c.i"
    for r in c.execute(cq):
        if r['i'] in done:continue
        name='static_assert' if r['kind']=='compile assertion' else re.split(r'\s*←|；',r['phrase'])[0].strip().split('::')[-1]
        if not lowcheck.fullmatch(name):continue
        try:n=int(r['lo'])
        except ValueError:skip['generated html']+=1;continue
        ss=lines(r['repo'],r['blob']);bl=r['blob'];stmt=r['statement'];lo=r['ua'] or n;hi=r['ub'] or n
        if r['kind']=='compile assertion':
            e=condition(stmt)
            if not e:e=condition('\n'.join(ss[n-1:min(n+10,len(ss))]))
            if not e:skip['missing exact condition']+=1;continue
            name,expr,diag=e;args=[expr];end=int(r['hi'] or n)
        else:
            fs=direct(r['repo'],bl,n,name)
            if len(fs)!=1:
                if len(fs)>1:
                    tail=r['phrase'].partition(' ← (')[-1].removesuffix(')') if ' ← (' in r['phrase'] else r['phrase'].partition('；')[-1];sub=[e for e in fs if re.sub(r'\s+','',e[3])==re.sub(r'\s+','',tail)]
                    if len(sub)==1:fs=sub
                if len(fs)!=1:skip['multiple/indirect assertions']+=1;continue
            _,end,_,arg,_,_=fs[0];args=angle_fields(arg);diag=''
            if not args:skip['unresolved shape of call']+=1;continue
        caller=r['test'] or r['before'] or r['scope'];rawscope='\n'.join(ss[max(lo-1,0):min(hi,len(ss))]);allargs=', '.join(args);terms,other=extract_near(ss,n,lo,hi,allargs,[]);p=r['path'];rev=r['revision']
        if stdpaths.search(p) and not specials.search(data(clean(rawscope.encode(),True))) and not specials.search(allargs) and (re.search(r'cuda::std::|std::|is_same|is_nothrow|stdexcept|throw|make_pair|tuple|get<',rawscope) or re.search(r'libcudacxx/test/libcudacxx/std/',p)):
            out.append((r['i'],ROLE,'',r['repo'],rev,p,bl,n,end,caller,name,repr(args),repr(terms),repr(other),r['hash'],'该固定测试体/原句的比较或类型 trait 属普通 C++ 标准语义；已剔除显式 CUDA 特有对象、原子/设备等待和目标分支候选。测试体哈希及实际预期留证。'));continue
        if name=='static_assert' and re.fullmatch(r'(?:\w+::)*test(?:_\w+)?(?:<[^;]+>)?\(\)',args[0]):
            # Resolve associated constexpr function body to its actual conditions; do not convert a bare test() into a GPU result.
            helper=args[0].split('::')[-1].split('(')[0].split('<')[0];body=next(((j+1,' '.join(ss[j:min(len(ss),j+30)])) for j,v in enumerate(ss) if re.search(r'\b(?:bool|constexpr\s+bool)\s+'+re.escape(helper)+r'\s*\(',v)),None)
            if body and re.search(r'\bassert\(|return\s+true',body[1]) and not specials.search(body[1]):
                out.append((r['i'],ROLE,'',r['repo'],rev,p,bl,n,end,caller,name,repr(args),repr(terms),str(body[0]),r['hash'],'该式只在常量求值阶段调用同文件已定位的布尔测试。实际验证语句和输入属 helper，未据此声称设备执行。'));continue
            if body:terms.append(body)
            else:skip['constexpr helper not identified']+=1;continue
        if len(allargs)>900:skip['long expression']+=1;continue
        if len(args)==1 and re.fullmatch(r'(?:pass(?:ed)?|result|success|status|correct)',args[0]) and not terms and not other:
            skip['no producer for bool/result']+=1;continue
        # Coverage is the expectation expressed by the fixture. Additional controls/alternative source branches remain distinguishable.
        if name.startswith(('EXPECT_EQ','ASSERT_EQUAL','EXPECT_TRUE','ASSERT_TRUE')) and args and ('TestAll' in allargs or 'TestSmall' in allargs):category='验证驱动的返回和退出';meaning='源码要求这个驱动的布尔/比较结果成立；驱动中资源跳过、构建拒绝与真正比较输出要分别核。'
        elif 'NEAR' in name or 'ALMOST' in name or 'almost_equal' in name:category='容差和近似比较';meaning='此处用近似比较检查数值或范围。显式误差项保留；未给 epsilon 的 helper 要依本版本重载。'
        elif 'DEATH' in name or 'THROW' in name:category='预期拒绝或进程退出';meaning='负例期待执行指定语句后出现对应的退出/异常；这条测试不作为正常计算结果。'
        elif name=='static_assert' or name.startswith('CUTE_STATIC_ASSERT'):category='实例化时的类型和数值性质';meaning='本实例的编译期条件必须为真。测试表达式在实例化阶段验证，单凭此项没有运行样本。'
        elif len(args)>=2 and (name in ('EXPECT_EQ','ASSERT_EQ','ASSERT_EQUAL','ASSERT_EQUAL_QUIET','assert_equal') or 'EQUAL' in name):category='值、迭代器或数组比较';meaning='比较两侧实际值（或该 helper 的逐元素比较）。返回的迭代器位置、输出数组及状态码应分别核。'
        else:category='运行时断言与输入谓词';meaning='固定检查点要求写明的条件成立。标准 assert 的生效还受 NDEBUG；测试框架和库内部断言按各自原宏。'
        firstarg=allargs;bindings=tuple((flat(v) for j,v in terms if len(v)<=220));producer=tuple(flat(v) for j,v in other if len(v)<=240)
        parent=caller if not bindings and not producer and re.search(r'\b(?:pass|result|ref|expected|actual|test|ok)\b',allargs) else ''
        if not (bindings or producer) and len(args)==1 and args[0].strip() in ('true','false','0','1'):category='测试框架的固定布尔对照'
        key=(category,name,tuple(args),bindings,producer,parent,r['control'])
        groups[key].append((dict(r),n,end,terms,other,caller,meaning))
    docs=defaultdict(list)
    for key,xs in sorted(groups.items()):
        cat,name,args,binds,producer,par,ctrl=key;tag='expect-'+hash_text(repr(key))[:13];r,n,e,_,_,caller,m=sorted(xs,key=lambda a:a[0]['repo']!='reference-projects/cutlass')[0]
        evidence=url(r['repo'],r['revision'],r['path'],n,e);inputs='；'.join(htmlcode(v) for v in binds+tuple(v for v in producer if v not in binds))
        # Show one concrete, checked fixture with its real expectation. A distinct actual set of source inits is a different result row.
        desc='<br>'.join(htmlcode(v) for v in args);docs[cat].append('| <a id="'+tag+'"></a>'+htmlcode(name)+' | '+desc+' | '+(inputs or (htmlcode(par) if par else '按此固定重载或模板实参'))+('；控制 '+htmlcode(ctrl) if ctrl else '')+' | ['+Path(r['path']).name+' L'+str(n)+']('+evidence+') |')
        for z,a,b,de,ot,owner,msg in xs:out.append((z['i'],READ,pg+'#'+tag,z['repo'],z['revision'],z['path'],z['blob'],a,b,owner,name,repr(args),repr(de),repr(ot),z['hash'],msg))
    body=['[真实流、事件与验证](stream-event-and-validation.md) · [GPU Wiki](../../README.md#by-problem)']
    for cat,rs in sorted(docs.items()):body+=['## '+cat,'<details>\n<summary>按实际预期、输入或验证函数查看</summary>\n','| 原检查方式 | 要求的谓词或比较双方 | 同作用域的实际输入/计算与条件 | 固定原件 |\n|---|---|---|---|\n'+'\n'.join(rs),'</details>']
    outpage(pg,'如何从 CUDA 单测恢复验收的数值、类型和失败路径','先核比较的对象：长度或返回迭代器属于范围，输出 tensor 属于数值，status 与 bool 属于控制流。同一测试可有多个独立检查。形状与输入可能来自模板、测试参数或初始化表达式；每行是固定代码规定的预期，实际是否运行取该次构建及测试报告。','\n\n'.join(body))
    patch('programming/cuda-cpp/stream-event-and-validation.md',[('r16-native-oracles','### 如何区别单测究竟比较值、范围还是驱动返回\n\n定位分配/初始化和真实操作，再核断言比较的两侧与容差。 [各类原检查和当时输入](validation-predicates-and-expected-results.md)')])
    dump('r16_b2_check_members.tsv.gz','member status primary repo revision path blob first last caller macro operands source_initializers algorithm_sources original_scope_sha256 reason',out);print('oracle slots',len(out),len(groups),skip)
if __name__=='__main__':make()
