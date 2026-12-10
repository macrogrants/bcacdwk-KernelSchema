from r16_b2_help_index import *
from r16_b2_transport_reading import operation,doc_question
from r16_b2_sites import clean,pair
from r16_b2_old2_review import cj
from r16_b2_ptx import ranges,decode
from r16_b2_collective import outpage
from r16_b2_source_effects import splitargs
from r16_b2_client_fallback import scan
from r16_b2_client_r11 import mean
from os.path import commonprefix
pages={'comm':'programming/cuda-cpp/communication-requests-and-window-lifetimes.md','interface':'programming/cuda-cpp/communication-source-inputs.md','build':'programming/cuda-cpp/communication-build-and-error-paths.md','tensors':'programming/cute-cpp/client-layout-and-type-contracts.md'}
titles={'comm':'通信请求、注册窗口与完成条件','interface':'按输入、返回和状态核对通信库调用','build':'通信与张量库的目标门槛、拒绝条件和工具窗口','tensors':'调用方内嵌 CUTLASS 的布局与实例合同'}
FIX={'comm':'向 peer 提交数据前核团队、内存注册及地址/offset。调用返回、GPU/网络进度、可见性与缓冲归还分开记录。','interface':'先判该位置是声明、调用、回调表还是宏。输入的实际对象、指针和返回路径放在同一个问题里。','build':'宏和 constexpr 是不同的编译门槛，warmup、capture、replay 与真实设备计时采用各自的窗口。','tensors':'从原参数次序和模板声明找出产生布局、类型或数值的操作。同名包装按已知形参和目标核验。'}
def href(repo,rv,p,a,b):return url(repo,rv,p,a,b).replace('git@github.com:','https://github.com/').replace('//blob/','/blob/').replace('.md#','.md?plain=1#')
def compact(s):return re.sub(r'\s+','',s)
def tok(s):return set(re.findall(r'\b[A-Za-z_]\w*\b',s))
def normalize(s):return ' '.join(s.split())
def first_native(ss,n,h):return normalize(' '.join(v.strip() for v in ss[n-1:h]))
@lru_cache(32)
def buf(repo,bl):
    ss=lines(repo,bl);raw='\n'.join(ss).encode();masked=clean(raw,True);norm=clean(raw);br=pair(masked);offs=[0,*[m.end() for m in re.finditer(b'\n',raw)]];return raw,masked,norm,br,offs
@lru_cache(None)
def cands(rp,s):
    return list(CON.execute('select * from defs where repo=? and name=?',(rp,s)))
def choose(rp,p,s,ln,args):
    opts=cands(rp,s);local=[r for r in opts if r['path']==p and r['a']<=ln<=r['b'] and (r['a']==ln or ln-r['a']<4)]
    if local:return local[:4]
    if not opts:return []
    if args is not None:
        try:n=len(splitargs(args.strip()[1:-1]))
        except Exception:n=-1
        filt=[z for z in opts if z['kind'] not in ('function body','declaration') or not json.loads(z['formals']) or len(json.loads(z['formals']))==n or any('=' in v or '...' in v for v in json.loads(z['formals']))];opts=filt or opts
    def rate(z):
        q=z['path'];d=len(commonprefix((p.split('/'),q.split('/'))));return (z['path']==p,d,z['kind'] in ('function body','macro','type alias'), 'impl' in q)
    opts=sorted(opts,key=rate,reverse=True);best=[x for x in opts if rate(x)==rate(opts[0])];return best[:12]
def observed(r,nm):
    ef=json.loads(r['effects']);fml=json.loads(r['formals']);reg=r['kind'];sig=r['signature'];body=lines(r['repo'],r['blob'])[r['a']-1:r['b']]
    if reg=='macro':
        x=ef[0][1] if ef else '';return '宏参数 '+sig+' 展开为 '+x[:400] if x else '此预处理名字没有替换体。'
    if reg=='type alias':return '类型等于 '+sig
    if reg=='enum_specifier':return '声明选项 '+', '.join(v[1] for v in ef if v[0]=='enum')[:700]
    if reg in ('class_specifier','struct_specifier','union_specifier'):return '所选类型 '+sig+'；原声明的成员 '+', '.join(v[1] for v in ef[:3])[:280]
    if reg=='declaration':return '原型 '+sig[:480]+'；此处本身没有函数体。'
    if reg=='function body':
        close=normalize(' '.join(body));ret=[v[1] for v in ef if v[0]=='return'];calls=[v[1]+' '+v[2] for v in ef if v[0]=='call' and nm!=v[1]];ass=[v[1] for v in ef if v[0]=='assign'];guards=[v[1] for v in ef if v[0]=='if']
        if ret or calls or ass:return ('条件 '+ ' / '.join(dict.fromkeys(guards))[:140]+'；' if guards else '')+('体内 return '+ ' / '.join(dict.fromkeys(ret))[:270]+'；' if ret else '')+('调用 '+ ' / '.join(dict.fromkeys(calls))[:205]+'；' if calls else '')+('写入 '+ ' / '.join(dict.fromkeys(ass))[:180] if ass else '')
        if re.search(r'\{\s*\}',close):return '该具体函数体为空。'
        return '原定义的有序形参 '+', '.join(fml)
    return ''
def native_syntax(rp,bl,n,s):
    raw,masked,norm,br,offs=buf(rp,bl);ss=lines(rp,bl);lo=offs[n-1];hi=offs[n] if n<len(offs) else len(raw);sl=masked[lo:hi];hits=[];name=s.encode()
    if not re.fullmatch(rb'[a-zA-Z_]\w*',name):return []
    for m in re.finditer(rb'(?<!\w)'+re.escape(name)+rb'(?!\w)',sl):
        pos=lo+m.start();end=lo+m.end();cut=masked[end:end+2000];tm=re.match(rb'\s*(<[^();{}]{1,650}>)?\s*\(',cut)
        if tm:
            at=end+tm.end()-1;cl=br.get(at)
            if cl is None:continue
            args=flat(norm[at:cl+1].decode(errors='replace'));tp=flat(norm[end:at].decode(errors='replace'));a=n;b=bisect.bisect_right(offs,cl)
            if len(args)>2700:continue
            pfx=norm[max(lo,pos-110):pos].decode(errors='replace');pfx=re.search(r'([\w:]+(?:(?:->|\.)[\w]+)*(?:->|\.|::))\s*$',pfx);w=(pfx[1] if pfx else '')+s+tp;hits.append(('调用或签名',w,args,a,b))
        else:hits.append(('名字的使用',s,flat(ss[n-1]),n,n))
    return hits
def asm_evidence(rp,bl,n,s):
    ss,starts,arr=ranges(rp,bl);i=bisect.bisect_right(starts,n)-1
    if i>=0 and arr[i][0]<=n<=arr[i][1] and s in arr[i][3]:
        a,b,asm,body=arr[i];q=re.search(re.escape(s)+r'[\w.:]*',body);op=q[0] if q else s;_,ans=decode(op,body)
        if ans:return ('inline PTX',op,body[:450],ans,'',READ,a,b,())
    msg=ss[n-1].strip()
    if s in msg and re.search(r'INVALID_CONTROL|assert|not enabled|without|not supported|//|include',msg,re.I):return ('未启用路径的文字或诊断',s,msg,'该位置记录诊断、include 或注释；其宏分支没有在此处发出这一 PTX 拷贝。','',ROLE,n,n,())
    return None
def visible_branch(ss,n):
    stack=[]
    for s in ss[:n-1]:
        m=re.match(r'^\s*#\s*(if|ifdef|ifndef|elif|else|endif)\b(.*)',s)
        if not m:continue
        v=m[1]+' '+m[2].strip()
        if m[1].startswith('if'):stack.append(v)
        elif m[1]=='endif' and stack:stack.pop()
        elif stack:stack[-1]=v+'，前置分支未选'+' ('+stack[-1][:100]+')'
    return ' / '.join(stack[-3:])
def pp_body(ss,n):
    v=[];depth=0
    for j in range(n,min(n+180,len(ss))):
        s=ss[j].strip()
        if re.match(r'#\s*(if|ifdef|ifndef)\b',s):depth+=1
        if re.match(r'#\s*(else|elif|endif)\b',s):
            if depth==0:break
            if re.match(r'#\s*endif',s):depth-=1
        if not s or s.startswith(('//','/*','*')):continue
        if len(v)<4:v.append((j+1,s))
    return v
def source_block(ss,n):
    a=n
    while a>1 and ss[a-2].rstrip().endswith('\\'):a-=1
    b=n
    while b<len(ss) and ss[b-1].rstrip().endswith('\\'):b+=1
    return a,b,first_native(ss,a,b)
def retpy(ss,n,k,s):
    try:t=ast.parse('\n'.join(ss))
    except SyntaxError:return None
    name=s.split('(')[0].split('.')[-1];fs=[x for x in ast.walk(t) if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) and x.name==name and x.lineno<=n<=x.end_lineno]
    if not fs:return None
    f=fs[-1];walk=[f];vals=[]
    while walk:
        v=walk.pop()
        if v is not f and isinstance(v,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Lambda)):continue
        if '返回' in k and isinstance(v,ast.Return):vals.append(ast.unparse(v.value) if v.value else 'None')
        if '入口' in k and isinstance(v,ast.Call):vals.append(ast.unparse(v.func))
        walk.extend(ast.iter_child_nodes(v))
    if '入口' in k and not vals:return None
    return ('Python 返回/转调',f.name,'('+ast.unparse(f.args)+')',('实际 return ' if '返回' in k else '直接调用 ')+ ' / '.join(dict.fromkeys(vals or ['None（隐式）'])), '',READ if '返回' in k else ROLE,f.lineno,f.end_lineno,())
def callread(rp,p,bl,n,name,base,expected=None):
    s=fnleaf(name);ss=lines(rp,bl);l=ss[n-1].strip()
    if not s:return None
    items=native_syntax(rp,bl,n,s)
    if not items:return None
    if expected:
        hits=[v for v in items if compact(v[2])==compact(expected)]
        if hits:items=hits
        elif len(items)>1:return None
    all_items=items
    typ,w,ar,a,b=items[0];defs=choose(rp,p,s,n,ar if typ=='调用或签名' else None);ans=operation(name,p) or mean.get(s,'');defs0=[];summaries=[];ds=[]
    for z in defs:
        fx=observed(z,s)
        if fx and fx not in summaries:summaries.append(fx);ds.append(z)
    declaration=next((z for z in ds if z['path']==p and z['a']<=n<=z['b'] and (z['a']==n or n-z['a']<4)),None)
    if declaration and declaration['a']<=n<=declaration['a']+3:
        title='版本原型/实现';typ=declaration['kind'];w=s;ar=declaration['signature'];b=max(n,min(declaration['b'],n+25))
    else:title='调用位置与绑定'
    if not ans and not summaries and typ=='名字的使用':
        if re.search(r'#\s*define|sizeof|decltype|\b(?:using|typedef|class|enum|struct|typename)\b',l):ans='这里只在类型、声明或预处理表达式中引用此名；保留其确切源码语境。'
        else:return None
    if not ans and not summaries:return None
    for z in ds[:5]:defs0.append((z['path'],z['blob'],z['a'],z['b'],z['kind'],z['signature'][:600],observed(z,s)))
    if not ans:ans='检查该原型在这一版本的参数与正文中的真实返回、转调或写入。' if summaries else ''
    if summaries and len(summaries)==1:semantic=summaries[0][:1200]
    elif summaries:semantic='可选的不同形参/固定定义有 '+str(len(summaries))+' 组；'+ ' ／ '.join((z['signature'][:110]+' → '+y[:190]) for z,y in zip(ds[:4],summaries[:4]))
    else:semantic=''
    if typ=='名字的使用' and not declaration:grade=ROLE
    elif declaration and declaration['kind']=='declaration' and not operation(name,p):grade=ROLE
    else:grade=READ
    control=visible_branch(ss,n)
    if p.endswith('.h') and re.match(r'^#\s*define\b',l):grade=ROLE if not ans else READ
    if len(all_items)>1:
        forms=list(dict.fromkeys(v[1]+' '+v[2] for v in all_items))
        if len(forms)>1:ar=' ／ '.join(forms);b=max(v[-1] for v in all_items)
    return (title,w,ar[:2400],ans,semantic+('；'+control if control else ''),grade,a,b,tuple(defs0))
def enumrec(ss,n,s):
    rest='\n'.join(ss[n-1:min(n+200,len(ss))]);m=re.search(r'\benum(?:\s+(?:class|struct))?\s+'+re.escape(s)+r'\s*(?::[^{}]+)?\s*\{([^{}]+)\}',rest,re.S)
    if not m:return None
    opts=re.sub(r'/\*[\s\S]*?\*/|//[^\n]*',' ',m[1]);v=flat(opts);return ('枚举选择',s,v,'各项按列出的名字与显式/隐式取值选模式，枚举定义自身没有发出设备/网络操作。','',READ,n,n+rest[:m.end()].count('\n'),())
def flags0(src):
    return list(dict.fromkeys(re.findall(r'`([^`\n]{1,150})`|(?<!\w)(--[A-Za-z][A-Za-z_0-9-]+(?:=[\w./+-]+)?)|(?<!\w)([\d.]+\s?(?:GPU[s]?|GB/s|Gbps|ms|MB|GB|KiB|TB/s|ranks|nodes|workers|bytes|events|steps))\b',src))) 
def docrow(q,p,src,section,n,b,orig,kind):
    title,help0=doc_question(p,section,src)
    values=[next((f for f in t if f),'') for t in flags0(src)];values=[v for v in values if v]
    role=ROLE if re.search(r'^(?:This directory contains|Below is the main|The following figure|This section provides|This directory provides)',src,re.I) and len(values)<2 or re.search(r'^(?:Overview|Next-Steps|Best-practices|Road-Map|References)$',section,re.I) and ('roadmap' in section.lower() or 'next-' in section.lower()) else READ
    if kind=='r11_a_project_docs.tsv':
        facts=[]
        for field in ('source_api_with_lines','version_with_lines'):
            for term,loc in re.findall(r'(?:^| \| )(.+?)@(\d+)',orig.get(field,'')):
                facts.append((term,int(loc)))
        x=list(dict.fromkeys(z[0] for z in facts));original=lines(q['repo'],q['blob']);fp=[(ln,original[ln-1]) for word,ln in facts if 0<ln<=len(original)]
        words=' / '.join(x);inside='；'.join(flat(l)[:150] for ln,l in fp[:5]);return ('作者接口/最低版本',title,words+' '+(section or Path(p).name),help0,inside or '该原行无单独 ABI 字段。',READ if x else ROLE,n,b,())
    if kind=='原章局部阈值':
        # Record what the bound applies to instead of using the original standalone number as a GPU limit.
        return ('作者的条件值',section or title,src[:540],help0,'阈值按固定原段实际主体、单位和否定条件解释；尚非设备或网络的全局上限。',READ,n,b,())
    if kind=='authored table':
        return ('作者表的参数/数值',section or title,src,help0,orig.get('derived_fact') or orig.get('technical_operands',''),READ,n,b,())
    dv=orig.get('relationship','');sub=orig.get('subject','');special=[]
    for k,v in [('ncclInvalidUsage','非法使用返回 ncclInvalidUsage。'),('ncclSystemError','系统调用失败可报 ncclSystemError。'),('regIsGlobal','全局注册能力决定能否跨连接复用注册范围。'),('maxRecvs','maxRecvs 限制一份 grouped receive 可容纳的接收数。'),('NET_PLUGIN','库后缀选择与 NCCL_NET 的具体实现名分别处理。'),('forceFlush','forceFlush 决定接收后是否要求额外 flush。'),('resp_checksum','RDMA GET 的 body 可为空；不要将空 body 的校验当成数据损坏。'),('NCCL_PROFILE_EVENT_MASK','记录哪些事件取决于 mask；没记录的类别不能给出耗时。')]:
        if k.lower() in src.lower():special.append(v)
    if len(values)>14:values=values[:14]
    param='、'.join(values) or sub or section or Path(p).stem
    if 'README' in p and len(src)>0 and role==READ and not any((values,special,operation(sub,p))):
        # Concrete original subject and a finite condition, where old selectors only contained generic words.
        if len(src)<270:param=src
        else:param=(' '.join(src.split()[:30]))
    return ('原项目文档',title,param,help0,' '.join(special),role,n,b,())
def branch_entry(q,o,ss,n,b,key,kind):
    l=ss[n-1].strip();ln=first_native(ss,n,b);p=q['path'];src=flat('\n'.join(ss[n-1:b]));rp=q['repo'];bl=q['blob']
    if kind in ('条件编译','预处理分支生效的宏','目标或版本门禁') or (q.get('table') in ('r03_b_target_actions.tsv.gz','r11_a_targets.tsv.gz')):
        a1,b1,m=source_block(ss,n)
        gates=visible_branch(ss,n)
        if re.match(r'^#\s*(?:if|elif|else)',m):
            after=pp_body(ss,b1);active='；'.join(k for j,k in after);b2=after[-1][0] if after else b1
            if not active:return None
            return ('预处理与实际分支',key or m,m,'满足该原条件时进入所列分支，未选时走其他条件或 fallback，具体目标二进制需另查。',active,READ,a1,max(b2,b),())
        if re.match(r'^#\s*(?:define|undef|include)',m):return ('预处理名字/配置',key or m,m,'在该预处理守卫下定义、移除或引入相应名字；表的“目标字样”只能证明这个原源码路径。',gates,READ,a1,b1,())
        ahead=flat(' '.join(ss[max(0,n-3):min(n+3,len(ss))]));ret= '当前分支/返回式决定所列的目标、编译选项、数据类型或回退。' if re.search(r'\b(return|if|constexpr|using|case|else|target_compile|set)\b',ahead) else '目标拼写出现在该名称/文本或配置项；本行没有独立的设备支持断言。'
        return ('目标选取或标识',key or kind,l[:850],ret,gates,READ if '决定' in ret else ROLE,n,b,())
    if kind in ('compile assertion','编译门禁'):
        raw,mask,src0,pairs,breaks=buf(rp,bl);offset=breaks[n-1];window=mask[max(0,offset-20):breaks[n] if n<len(breaks) else len(raw)];m=re.search(rb'\b(?:static_assert|CUTE_STATIC_ASSERT(?:_V)?|_CCCL_STATIC_ASSERT)\s*\(',window)
        if m:
            start=max(0,offset-20)+m.end()-1;end=pairs.get(start)
            if end:
                assertion=flat(src0[start+1:end].decode(errors='replace'));b=max(b,bisect.bisect_right(breaks,end));gate=visible_branch(ss,n)
                return ('实例化约束',q.get('source_scope') or key,assertion,'实例化该模板时所列断言必须成立。dependent false 拒绝到达此 specialization 的实例；shape/rank、alignment、dtype 则分别约束实际选槽。',gate,READ,n,b,())
        if compact(key) in compact(src) and len(key)>4:return ('实例化约束',key,src,'所列谓词是原模板的必要条件。',visible_branch(ss,n),READ,n,b,())
    if kind in ('枚举接口','枚举的实际选项','具名枚举的声明值'):
        enum=enumrec(ss,n,key)
        if enum:return enum
        if kind=='具名枚举的声明值' and (key in ln or o.get('value','') in ln):return ('枚举成员或值',key,ln,'原枚举在本作用域将这一成员关联到显式值；使用该选项时才触发下游分支。','',READ,n,b,())
    if kind in ('宏的配置/表达式','预处理分支生效的宏') or kword(key)=='__VA_ARGS__':
        aa,bb,raw=source_block(ss,n)
        if '#define' in raw or re.match(r'^#\s*define',raw):
            return ('宏与原替换体',key,raw[:1150],'只在宏展开时传递所列参数或生成相应代码。__VA_ARGS__ 是实参 token pack；它自身不是具名库函数。',visible_branch(ss,aa),ROLE if key=='__VA_ARGS__' else READ,aa,bb,())
    if kind in ('绑定','类型声明','常数声明'):
        text='\n'.join(ss[n-1:min(n+12,len(ss))]);s=key.split(' = ')[0];s='dependent_false' if s=='dependent_' else s
        m=re.search(r'(?<!\w)'+re.escape(s)+r'\s*=\s*([^;]{1,620});',text,re.S) if s else None
        if m:return ('关联类型或常量',s,flat(m[1]),'在当前编译作用域把名字绑定到所列右式；模板依赖和架构 guard 仍作用于具体实例。',visible_branch(ss,n),READ,n,n+text[:m.end()].count('\n'),())
    if kind in ('返回对象合同','实际调用的入口'):return retpy(ss,n,kind,key)
    if kind=='Python boolean gate' or kind in ('测试参数或设备查询','实参合同') and p.endswith('.py'):
        try:tr=ast.parse('\n'.join(ss))
        except SyntaxError:return None
        for v in ast.walk(tr):
            if getattr(v,'lineno',999999)<=n<=getattr(v,'end_lineno',0):
                if isinstance(v,ast.Call) and ('parametrize' in ast.unparse(v.func) or leaf0(ast.unparse(v.func))==leaf0(key)):
                    return ('Python fixture/接口',ast.unparse(v.func),ast.unparse(v),'按所列参数名和取值构建测试实例；参数表本身不能证明运行或正确性。','',READ,v.lineno,v.end_lineno,())
                if isinstance(v,ast.Return) and kind=='Python boolean gate':return ('Python 返回分支',key,ast.unparse(v),'在所列函数和分支返回这一布尔值。',q.get('source_scope',''),READ,v.lineno,v.end_lineno,())
    if kind in ('文档量纲线索（需语义核）','文档工具命令的参数','工具选项','构建作用','目标/选项','原章局部阈值','authored table','作者段落中声明的关系','r11_a_project_docs.tsv') or p.endswith(('.md','.rst')):
        sec=o.get('section') or o.get('context') or q.get('source_scope') or next((k.lstrip('# ').strip() for k in reversed(ss[:n]) if k.startswith('#')), '')
        if kind in ('构建作用','工具选项','目标/选项') or 'CMake' in p:
            win=pp_body(ss,max(0,n-1)) if re.match(r'\s*(?:if|foreach)',l,re.I) else [];gate=visible_branch(ss,n);word=o.get('operand') or key
            return ('构建与工具参数',word,ln,'按源文件的 find_package、选项、目标链接或测量命令传递该参数；生成/编译与设备运行或计时分开。',gate or ' / '.join(v for j,v in win[:3]),READ,n,b,())
        return docrow(q,p,src,sec,n,b,o,kind)
    if kind in ('逐原件核过的含义','版本化通信 tuner ABI','版本/类型/数量的条件原句','API 参数声明'):
        hint=o.get('value') or o.get('requirement') or q.get('source_hint') or key
        return ('原定义及版本合同',key or kind,src[:860],hint,operation(key,p),READ,n,b,())
    if kind=='PTX spelling':return asm_evidence(rp,bl,n,key.split('；')[0])
    return None
def leaf0(x):return x.split('::')[-1].split('.')[-1]
def kword(s):return s.strip()
def rootkey(q,o,axis):
    k=q.get('kind') or q.get('source_kind') or o.get('type') or o.get('knowledge_status') or '源定义'
    if axis=='R11':return k,q['subject']
    h=q['source_hint'];v=o.get('subject') or o.get('target') or o.get('callee') or o.get('symbol') or ''
    if not v:
        if ' ← ' in h:v=h.split(' ← ')[0]
        elif h:v=h.removeprefix('调用 ').split('；')[0].removeprefix('该实例通过编译的必要断言 ')
    return k,v
def run():
    global CON;CON=dbh();nh,rq,old=getrows()
    prior='r16_b2_transport_existing_r11.tsv.gz'
    if not (D/prior).exists():
        requested={(z['table'],z['physical']) for z in rq};snap=[z for z in records('r16_b2_R11_status.tsv.gz') if (z['table'],z['physical']) in requested and z['status']!='pending']
        assert len(snap)==110,len(snap)
        dump(prior,'table physical status primary reason',[(z['table'],z['physical'],z['status'],z['primary'],z['reason']) for z in snap])
    known={(z['table'],z['physical']):z for z in records(prior)};out_h=[];out_r=[];rem=[];inc=defaultdict(set);positions=[];evidence=[]
    for ax,sets in [('H1',nh),('R11',rq)]:
        for q in sets:
            rp,rv,p,bl=q['repo'],q['revision'],q['path'],q['blob'];t=q['table'];i=q['physical'];orig=old[t,int(i)];key=(t,i);kind,s=rootkey(q,orig,ax);uid=q.get('member') or t+'@'+i;ss=lines(rp,bl);assert tree(rp)[p]==bl,(rp,p)
            if ax=='R11' and key in known:r=known[key];out_r.append((t,i,r['status'],r['primary'],'已有本原件全坐标独立回执。'+r['reason']));continue
            nums=[int(q['first'])] if ax=='H1' else list(unpack(q['original_locations']));hi0=int(q['last'] or q['first']) if ax=='H1' else None;success=[];fail=[]
            for ln in nums:
                assert 0<ln<=len(ss),(p,ln);hi=hi0 or ln
                z=branch_entry(q,orig,ss,ln,hi,s,kind)
                if not z and p.endswith(('.cu','.cuh','.c','.cc','.h','.cpp','.hpp','.inl','.hh')):
                    z=callread(rp,p,bl,ln,s,kind,q.get('source_hint','').partition(' ← ')[2] or None)
                if not z:
                    from r16_b2_transport_final import remainder
                    z=remainder(q,orig,ss,ln,hi,s,kind)
                if not z:fail.append(ln);continue
                form,name,actual,meaning,condition,grade,a,b,alternatives=z;actual=normalize(str(actual));condition=normalize(str(condition));name=normalize(str(name));meaning=normalize(str(meaning))
                if not (actual and meaning and 0<a<=b<=len(ss)):fail.append(ln);continue
                cat='comm' if form in ('原项目文档','作者接口/最低版本','作者的条件值','作者表的参数/数值') else 'build' if form in ('实例化约束','预处理与实际分支','预处理名字/配置','构建与工具参数','目标选取或标识','宏与原替换体') else 'tensors' if rp.endswith(('cute-gemm','hpc-ops')) and 'cutlass' in p.lower() else 'interface'
                grp=(cat,form,name,actual,meaning,condition);tag='usage-'+hash_text(repr(grp))[:14];dest=pages[cat]+'#'+tag;inc[grp].add((rp,rv,p,bl,a,b));success.append((ln,grade,dest));evidence.append((ax,uid,t,i,ln,rp,rv,p,bl,a,b,form,name,actual,meaning,condition,repr(alternatives),grade,dest))
            if not fail and nums and set(nums)=={r[0] for r in success}:
                g=READ if all(z[1]==READ for z in success) else ROLE;pri=' | '.join(dict.fromkeys(z[2] for z in success));why='固定源码逐个问题核到实际元素、原条件/ABI、作用/返回与相应的生效范围。'
                if ax=='R11':out_r.append((t,i,'read' if g==READ else 'catalog',pri,why))
                else:out_h.append((uid,g,pri,why,rp,rv,p,bl,int(q['first']),int(q['last'] or q['first'])))
            else:rem.append((ax,uid,t,i,rp,rv,p,bl,kind,s,','.join(map(str,fail)),','.join(map(str,nums))))
    groups=defaultdict(lambda:defaultdict(list))
    for (cat,form,name,actual,msg,condition),vs in sorted(inc.items()):
        tag='usage-'+hash_text(repr((cat,form,name,actual,msg,condition)))[:14];rp,rv,p,bl,a,b=sorted(vs)[0];u=href(rp,rv,p,a,b)
        groups[cat][form,name if form in ('原项目文档','作者接口/最低版本') else fnleaf(name) or name,msg].append('| <a id="'+tag+'"></a>'+cj(name)+' '+cj(actual)+' | '+(cj(condition) if condition else '见所列原定义/使用条件')+' | [原位]('+u+') |')
    for cat,topics in groups.items():
        bdy=['[通信和运行条件](../cuda-cpp/launch-and-data-movement.md) · [Wiki 入口](../../README.md#by-problem)']
        for (form,name,msg),rs in sorted(topics.items()):bdy+=['<details>\n<summary>'+html.escape(form+' · '+name)+'</summary>\n',msg.replace('|','&#124;'),'| 具体名字和输入/条件 | 确定的控制或候选定义 | 实物 |\n|---|---|---|\n'+'\n'.join(rs),'</details>']
        outpage(pages[cat],titles[cat],FIX[cat],'\n\n'.join(bdy))
    patch('programming/cuda-cpp/launch-and-data-movement.md',[('r16-client-plugin-requests','### 如何核对 NCCL/NIXL 的版本、注册与实际完成\n\n'+' · '.join('['+titles[cat]+']('+os.path.relpath(pages[cat],'programming/cuda-cpp')+')' for cat in sorted(groups)))])
    dump('r16_b2_client_A_native.tsv.gz','member status primary reason repo revision path blob first last',out_h);dump('r16_b2_client_A_R11.tsv.gz','table physical status primary reason',out_r);dump('r16_b2_transport_evidence.tsv.gz','axis key table physical selected_line repo revision path blob first last interpretation symbol actual verified_semantics actual_guard_or_effect matched_definitions status primary',evidence);dump('r16_b2_transport_unmatched.tsv.gz','axis key table physical repo revision path blob kind subject missed requested',rem);print(len(out_h),len(out_r),Counter(r[0] for r in rem),len(evidence),len(inc))
if __name__=='__main__':run()
