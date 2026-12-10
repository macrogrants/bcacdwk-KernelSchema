from r16_a2_core import *
from r16_a2_db import DB
from r16_b2_sites import clean,perline_guard
from r16_b2_compact_bindings import trienode
import sqlite3,html
def code(s):return '<code>'+html.escape(s).replace('|','&#124;')+'</code>'
def argv(s):
    out=[];par=bra=brk=angle=0;word='';q='';esc=False
    for ch in s:
        if q:
            word+=ch
            if ch==q and not esc:q=''
            esc=ch=='\\' and not esc;continue
        if ch in ('"',"'"):q=ch;word+=ch;continue
        if ch=='(':par+=1
        if ch==')':par-=1
        if ch=='{':bra+=1
        if ch=='}':bra-=1
        if ch=='[':brk+=1
        if ch==']':brk-=1
        if ch==',' and not (par or bra or brk or angle):out.append(word.strip());word=''
        else:word+=ch
    if word.strip():out.append(word.strip())
    return out
def run():
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row;documents=defaultdict(lambda:defaultdict(list));cc=[];wit=[]
    def put(key,p,title,row,rs,semantic):
        sig='build-'+digest(repr(key))[:13];ad=p+'#'+sig
        documents[p][title].append('| <a id="'+sig+'"></a>'+row+' |')
        for r,statement,astcond in rs:cc.append((r['i'],READ,ad,semantic,r['repo'],r['revision'],r['path'],r['blob'],r['lo'],r['hi'],digest(statement)));wit.append((r['i'],ad,statement,astcond,r['owner'],r['control'],r['lexical_guard']))
    files={};sections=defaultdict(list)
    for r0 in db.execute("select h.*,s.statement,s.a,s.b,s.before,s.control,s.lexical_guard,u.name owner from h join sites s using(i) left join units u using(uid) where h.kind in ('CUDA launch','目标或版本门禁','预处理分支生效的宏') order by repo,path,lo"):
        r=dict(r0);address=(r['repo'],r['path'],r['blob'])
        if address not in files:files[address]=db.execute('select raw from sources where repo=? and path=?',address[:2]).fetchone()[0].splitlines()
        ss=files[address];n=r['lo'];context=' '.join(ss[n-1:min(len(ss),int(r['hi'] or n)+12)])
        if r['kind']=='CUDA launch':
            # Capture explicitly written kernel, configuration and launch parentheses. Do not assign a numerical grid where the caller passes a symbolic dim3.
            m=re.search(r'<<<\s*(.*?)\s*>>>\s*\(',context)
            if not m:continue
            vals=argv(m[1]);args_text=context[m.end():];end=args_text.find(';')
            if len(vals) not in (2,3,4) or ';' in m[1] or len(m[1])>460:continue
            name=re.search(r'(?:^|; )([^;{}]*?)<<<',context)
            symbol=r['phrase'].split('；')[0].split(';')[0].replace('kernel ','').strip()
            if len(symbol)>165 or not symbol:continue
            ck=(symbol,tuple(vals),r['control'],r['lexical_guard'],r['before']);sections[('launch',ck)].append((r,context[:m.end()+min(max(end,0)+1,410)],r['control']))
        else:
            m=re.match(r'\s*#\s*(if|ifdef|ifndef|elif)\s+(.+)',ss[n-1])
            if not m:continue
            j=n;line=m[2]
            while line.rstrip().endswith('\\') and j<len(ss) and j-n<12:
                line=line.rstrip().rstrip('\\')+' '+ss[j].strip();j+=1
            line=re.sub(r'//.*','',line).strip()
            if not re.search(r'CUDA|CUDACC|SM[0-9]{2,3}|ARCH|NCCL_VERSION|HIP_VERSION|ROCM_VERSION|CUDART_VERSION|NVCC',line,re.I):continue
            first=j;dep=0;body=[];alt=[]
            for k in range(j,min(len(ss),j+3500)):
                l=ss[k].strip()
                if re.match(r'#\s*(if|ifdef|ifndef)\b',l):dep+=1
                elif re.match(r'#\s*endif\b',l):
                    if dep==0:break
                    dep-=1
                elif dep==0 and re.match(r'#\s*(else|elif)\b',l):
                    alt.append((k+1,l))
                    if not body:break
                if not alt and l and not l.startswith(('//','/*','*','}')):body.append((k+1,l))
                if len(body)>700:break
            if not body:continue
            action=next(((k,l) for k,l in body if re.search(r'\b(?:return|asm|static_assert|throw|cuda|template|using|__device__|constexpr)|^#\s*(?:define|error|include)',l)),body[0])
            if len(line)>450 or len(action[1])>350:continue
            ck=(m[1],line,r['lexical_guard'],action[1],tuple(x[1] for x in alt));sections[('arch',ck)].append((r,'\n'.join(ss[n-1:j]),str(action)+' | '+repr(alt)))
    P='programming/cuda-cpp/target-selection.md'
    for (k,key),rs in sorted(sections.items(),key=lambda z:repr(z[0])):
        r=rs[0][0];u=ref(r['repo'],r['revision'],r['path'],r['lo'],int(r['hi'] or r['lo']));who=r['before'] or r['owner'] or Path(r['path']).name
        if k=='launch':
            name,vals,ctrl,g,scope=key;vs=tuple(vals)+('0（缺省动态 shared）','缺省 stream') if len(vals)==2 else tuple(vals)+('缺省 stream',) if len(vals)==3 else vals
            row=code(name)+' | '+' / '.join(code(v) for v in vs)+' | '+code(' && '.join(x for x in (g,ctrl) if x) or who)+' | [原 launch]('+u+')'
            put(key,P,'原生 launch：grid / block / 动态 shared 字节 / stream',row,rs,'完整 triple-chevron 配置，保留动态实参、调用者/守卫、shared 与 stream；未据此判实际运行。')
        else:
            kind,test,g,act,branches=key;row=code('#'+kind+' '+test)+' | '+code(act)+' | '+code(g or '原文件顶层条件')+' | [原分支]('+u+')'
            put(key,P,'目标/工具链条件及该分支实际承载的动作',row,rs,'完整条件和该分支中真实的实现/声明或拒绝动作；编译门限与设备型号分开。')
    for pg,parts in documents.items():
        text='__CUDA_ARCH__ 等值在编译设备分支时决定代码是否存在，CUDART_VERSION/编译器版本是另一维。比如针对 >800 的分支在 800 和 900 下结论不同；不能据名称推定一个 cubin 已装入哪张设备。triple-chevron 的前两项是 grid/block，第三项是动态 shared 字节，第四项是 stream；同一 grid 数不保证驻留或时长相同。'
        for section,ls in sorted(parts.items()):text+='\n\n<details>\n<summary>'+section+'</summary>\n\n| 对象/条件 | 配置或受控动作 | 上下文 | 证据 |\n|---|---|---|---|\n'+'\n'.join(ls)+'\n\n</details>'
        wiki_section(pg,'native-arch-and-launch','怎样从实际源码区分编译架构门槛与一次 launch 的参数？',text)
    save('r16_a2_arch_launch_members.tsv.gz','member status primary reason repo revision path blob lo hi sha256',cc)
    save('r16_a2_arch_launch_evidence.tsv.gz','member primary source_expr actual_payload_or_control owner source_branch macros',wit)
    print(len(cc),'native gates and launches')
if __name__=='__main__':run()
