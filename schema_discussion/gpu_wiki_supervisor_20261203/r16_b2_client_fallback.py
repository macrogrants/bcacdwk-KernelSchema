from r16_b2_core import *
from r16_b2_sites import clean
from r16_b2_client_r11 import mean,leaf,flat
from functools import lru_cache
@lru_cache(24)
def py_evidence(raw):
    try:root=ast.parse(raw)
    except SyntaxError:return [],[]
    return [n for n in ast.walk(root) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))],[(n.lineno,n.end_lineno) for n in ast.walk(root) if isinstance(n,ast.Constant) and isinstance(n.value,str) and n.end_lineno>n.lineno]
@lru_cache(24)
def cppbuf(raw):
    input0=raw.encode();a=clean(input0,True).decode('utf8',errors='replace').splitlines();b=clean(input0).decode('utf8',errors='replace').splitlines();return a,b
def scan(text,op='(',cl=')'):
    depth=0
    for i,c in enumerate(text):
        if c==op:depth+=1
        if c==cl:
            depth-=1
            if depth==0:return i
def extra(raw,ss,p,n,s,nm,py):
    if py:
        fun,strings=py_evidence(raw);v=next((f for f in fun if f.name==nm and f.lineno==n),None)
        if v:
            ops=[ast.unparse(x) for x in v.body if not (isinstance(x,ast.Expr) and isinstance(x.value,ast.Constant) and isinstance(x.value.value,str))]
            terms=' '.join(ops);msgs= [ast.unparse(x.value) if x.value else 'None' for x in ast.walk(v) if isinstance(x,ast.Return)]
            use=flat(terms)[:430];ans='定义的参数与正常函数体分开核。'
            if not ops or ops==['pass']:ans='此定义的函数体为空操作，隐式返回 None；同名别的 pipeline 方法不能替代这条分支。'
            elif msgs:ans+='实际返回 '+ ' / '.join(dict.fromkeys(msgs))[:350]+'。'
            elif 'raise NotImplementedError' in terms:ans='该定义实际抛出 NotImplementedError，调用者需提供具体实现。'
            else:ans+='该函数经所列调用推进或归还状态，当前定义没有显式返回值。'
            return [('Python 方法定义',nm,ast.unparse(v.args),use,'',ans,'read',v.lineno,v.end_lineno)]
        generated=any(a<=n<=b for a,b in strings)
        if not generated:return []
        a0=b0=ss
    else:a0,b0=cppbuf(raw);generated=False
    if n>len(a0):return []
    line=a0[n-1];tail='\n'.join(a0[n-1:min(n+105,len(a0))]);source='\n'.join(b0[n-1:min(n+105,len(b0))]);rx=re.compile(r'(?<!\w)'+re.escape(nm)+r'\s*(?:(<[^(){};]{0,120}>)\s*)?\(');ev=[]
    for m in rx.finditer(tail):
        if m.start()>len(line):break
        i=m.end()-1;stop=scan(tail[i:])
        if stop is None or stop>2200:continue
        j=i+stop+1;fn=nm+(m[1] or '');a=n;b=n+tail[:j].count('\n');actual=flat(source[i:j]);post=tail[j:].lstrip();pre=tail[:m.start()].split('\n')[-1];ans=mean[nm]
        # A function definition has a body immediately following the function declarator; exclude conditional/control expressions.
        is_def=bool(re.match(r'^(?:(?:const|noexcept|override|final|__device__|__host__)\s*)*\{',post)) and not re.search(r'\b(?:if|for|while|switch|return)\b|[=.]|->',pre)
        if is_def:
            off=tail.find('{',j);en=scan(tail[off:],'{','}');body=source[off+1:off+en] if en is not None else '';b=n+tail[:off+en+1].count('\n') if en is not None else b
            if en is None:continue
            returns=re.findall(r'\breturn\s+([^;]{1,200});',flat(body));ops=flat(body)[:350]
            ans='该处是有序形参的定义。'+('某返回路径给出 '+ ' / '.join(dict.fromkeys(returns))[:400]+'。' if returns else '此函数体为空，调用不会推进或归还任何 stage。' if not ops else '函数体对 pipeline 或参数执行所列操作，是否等待由该实现的分支决定。')
            ev.append(('固定函数定义',fn,actual,ops,'',ans,'read',a,b))
        else:
            prefix=flat(pre);use=flat(source[:min(len(line)+1,j+100)])[:420]
            if nm=='size' and re.search(r'\.\s*$|->\s*$',prefix):ans='这里向接收对象查询 size；实际单位取决于该容器/张量或对象，显式模板和实参以原句为准。'
            if generated:ans+=' 此处由 Python 生成 C++ 源文字，仍需生成、编译及实际调用。'
            if any((x in source[:m.start()] for x in ('#define','\\'))) or n>1 and ss[n-2].rstrip().endswith('\\'):
                mode='宏展开的调用';ans+=' 该源在宏替换体中，只有展开后会走到这项操作。'
            else:mode='生成的 C++' if generated else '实参调用'
            ev.append((mode,fn,actual,use,'',ans,'read',a,b))
    if ev:return ev
    src=ss[n-1].strip()
    if re.search(r'(?<!\w)'+re.escape(nm)+r'(?!\w)',src) and (not re.search(r'(?<!\w)'+re.escape(nm)+r'(?!\w)',line) or src.startswith(('//','/*','*'))):
        return [('源注释或字面值',nm,src[:650],'','','该源行的匹配来自注释或文字表述；所见表达未提供这次运行/调用的实参。','catalog',n,n)]
    if nm=='size' and re.search(r'\bsize\b',line) and not re.search(r'\bsize\b\s*[<(]',line):
        return [('原命名成员或实参','size',src[:600],'','','这里提到名为 size 的已有参数、变量或字段；原行没有调用一个 size 函数。单位要看该对象的产生方。','catalog',n,n)]
    return []
