from r16_b2_calls import *
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
from r09_b_common import rows as rr
pg='programming/cuda-cpp/target-tags-and-compiled-branches.md'
@lru_cache(300)
def cpp_blocks(repo,bl):
    ss=lines(repo,bl);st=[];groups=[];direct={};i=0
    while i<len(ss):
        j=i;txt=ss[i].strip()
        while txt.endswith('\\') and j+1<len(ss):j+=1;txt=txt[:-1]+' '+ss[j].strip()
        m=re.match(r'#\s*(if|ifdef|ifndef|elif|else|endif|define|undef)\b\s*(.*)',txt)
        if m:
            op,val=m[1],m[2];val=val.split('//')[0].strip()
            if op in ('if','ifdef','ifndef'):
                cond=val if op=='if' else ('!' if op=='ifndef' else '')+'defined('+val+')';g={'begin':i+1,'branches':[],'end':None}
                cur={'lo':i+1,'header_end':j+1,'hi':None,'cond':cond,'prior':()};g['branches'].append(cur);groups.append(g);st.append(g)
            elif op in ('elif','else') and st:
                g=st[-1];old=g['branches'][-1];old['hi']=i;cur={'lo':i+1,'header_end':j+1,'hi':None,'cond':val if op=='elif' else 'else','prior':tuple(x['cond'] for x in g['branches'])};g['branches'].append(cur)
            elif op=='endif' and st:
                g=st.pop();g['end']=j+1;g['branches'][-1]['hi']=i
            for n in range(i+1,j+2):direct[n]=(op,val,st[-1] if st else None)
        i=j+1
    return ss,groups,direct
def effects(ls,a,b):
    rs=[]
    for n in range(a,b+1):
        l=ls[n-1].strip()
        if not l or l.startswith(('//','/*','*')):continue
        m=re.match(r'#\s*(define|undef)\s+(\w+)(?:\s+([^/]+))?',l)
        if m:rs.append((n,m[1]+' '+m[2]+(' '+m[3].strip() if m[3] else '')));continue
        if re.search(r'\basm\s*(?:volatile\s*)?\(|\bCUTE_INVALID_CONTROL_PATH\(|\bCUTLASS_NOT_IMPLEMENTED|\breturn\b|\b(?:TEST|CUTLASS_TEST_L\d)\(|\busing\s+\w+\s*=|\b(?:struct|class)\s+\w+(?:\s*[:{])|cudaLaunchKernel',l):rs.append((n,l))
    return rs
def run():
    c=sql();done=settled();src=dict(rr('r03_b_target_actions.tsv.gz'));rs11={r['R3_target_row']:(i,r) for i,r in rr('r11_a_targets.tsv.gz')};wanted={(r['table'],r['physical']) for r in records('r16_b2_R11_input.tsv.gz')}
    grouped=defaultdict(list);out=[];projection=[];miss=Counter();cmake=defaultdict(list);targets_to_h1={}
    origsrc={int(r['member']):r for r in records('r16_b2_scope_members.tsv.gz')}
    for r in c.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard,u.a ua,u.b ub from corpus c join sites s on s.i=c.i left join units u on u.uid=s.uid where c.tab='r03_b_target_actions.tsv.gz' or c.kind in ('目标或版本门禁','预处理分支生效的宏','预处理条件的具体效果','构建清单关系') order by c.blob,c.lo"):
        t=r['tab']=='r03_b_target_actions.tsv.gz';z=src.get(int(r['pos'])) if t else None
        try:n=int(z['hit_line'] if z else r['lo'])
        except ValueError:continue
        if r['i'] in done:
            if t:targets_to_h1[str(r['pos'])]=done[r['i']][:2]
            continue
        repo=r['repo'];p=r['path'];bl=r['blob'];ss,blks,dr=cpp_blocks(repo,bl);line=ss[n-1].strip();target=z['target'] if t else r['phrase'];state=READ;cls='';formula='';impact='';where=r['before'] or r['scope'];proof=[];alt=[];kind=(z['knowledge_status'] if z else r['kind'])
        if p.endswith(('.cmake','CMakeLists.txt')):
            j=n-1
            while j>max(0,n-180) and not re.match(r'\s*[A-Za-z_][A-Za-z_0-9]*\s*\(',ss[j]):j-=1
            src0=' '.join(x.strip() for x in ss[j:min(n+180,len(ss))]);m=re.match(r'(\w+)\s*\(([^)]*)\)',src0,re.S)
            if m:
                cls='CMake 目标、源文件及定义';formula=m[1]+'('+m[2].split()[0]+')' if m[2].split() else m[1];impact=line
                if line.endswith(('.cu','.cpp','.cuh')) or re.fullmatch(r'[a-zA-Z_0-9.-]+\)?',line):state=ROLE;impact+='；属于该 CMake 调用的注册/源文件操作数。'
                proof=[(j+1,flat(ss[j])),(n,line)]
        elif n in dr and dr[n][0] in ('if','ifdef','ifndef','elif','else','define','undef'):
            op,v,g=dr[n];cls='预处理条件与实际被选择的源码'
            if op in ('define','undef'):
                formula=((' && '.join(r['lexical_guard'].split(' && '))) or '该定义处');impact=op+' '+v;proof=[(n,line)]
            elif g:
                br=g['branches'];choose=next((b for b in br if b['lo']<=n<=b['header_end']),None)
                if choose and choose['hi'] is not None:
                    formula=choose['cond']+('；此前未命中的分支 '+' 或 '.join(choose['prior']) if choose['prior'] else '')
                    proof=effects(ss,choose['header_end']+1,choose['hi']);alt=[(q['cond'],effects(ss,q['header_end']+1,q['hi'] or q['header_end'])[:3]) for q in br if q is not choose]
                    if proof:
                        defines=[s for n,s in proof if s.startswith(('define ','undef '))]
                        impact='、'.join(dict.fromkeys(defines)) if defines else '；'.join(dict.fromkeys(s for n,s in proof[:4]))
                    else:
                        lo=choose['header_end']+1;span=[(i,ss[i-1].strip()) for i in range(lo,(choose['hi'] or lo)+1) if ss[i-1].strip() and not ss[i-1].lstrip().startswith(('/','*','#'))]
                        if span:proof=span;impact='；'.join(s for i,s in span[:3])
                        else:state=ROLE;impact='只包围另一预处理分支或结构位置；各实际宏/实现分别核。'
        elif p.endswith('.py'):
            miss['python AST independent pass']+=1;continue
        elif p.endswith(('.rst','.md','.html','.txt')):
            miss['source document independent pass']+=1;continue
        else:
            stmt=r['statement'] or line
            # Tags in string diagnostics, filenames, and entry names are different from an actual specialization guard.
            if re.search(r'(?i)^[ /\t*]*(?://|/\*|\*)|^\s*#\s*include',line):
                cls='注释、include 与显式注册';state=ROLE;formula=target;impact=line;proof=[(n,line)]
            elif re.search(r'\b(?:TEST|CUTLASS_TEST_L\d)\s*\(',line) or re.search(r'\bnamespace\s+\w*(?:sm|SM)\d+',line):
                cls='注释、include 与显式注册';state=ROLE;formula=target;impact=line;proof=[(n,line)]
            elif re.search(r'\b(?:using|typedef)\b|ArchTag|[Cc]ollective[Bb]uilder|KernelTma|TiledMma|KernelSchedule',stmt+' '+line):
                cls='模板参数与 schedule 标签';formula=target;impact=stmt;proof=[(n,line)]
                # Limit the claim to this source role; restore original param choices from the complete selected builder where available.
                state=ROLE if re.search(r'\b(?:Sm\d+|SM\d+[AF]?)\b',line) and ('模板实参' in kind or 'specialization' in kind) else READ
            elif re.search(r'\b(?:if|switch|case|return|defined)\b|NV_IF_TARGET|_CCCL_CUDA_COMPILER|ENABLE',stmt+' '+line):
                cls='目标检查与返回';formula=target;impact=stmt;proof=[(n,line)]
            else:cls='固定输入或软件目标名称';state=ROLE;formula=target;impact=line;proof=[(n,line)]
        if not cls or not formula or not impact:miss['conditional not resolved']+=1;continue
        if len(impact)>4500:miss['long formal needs dedicated scope']+=1;continue
        key=(cls,flat(formula),flat(impact),state)
        grouped[key].append((dict(r),n,target,where,proof,alt))
    buckets=defaultdict(list)
    for key,xs in sorted(grouped.items()):
        cls,formula,impact,state=key;tag='target-'+hash_text(repr(key))[:13];primary=pg+'#'+tag;r,n,target,who,pr,alt=xs[0];ls=lines(r['repo'],r['blob']);ends=[j for j,v in pr];tail=min(max(ends or [n]),n+16,len(ls));start=min([n]+ends) if cls.startswith('CMake') else n
        src0=url(r['repo'],r['revision'],r['path'],start,max(start,tail));view=htmlcode(impact) if state==READ else htmlcode(flat(impact))
        # Group CMake names and syntax witnesses by kind; never infer an actual build from this list.
        buckets[cls].append('| <a id="'+tag+'"></a>'+htmlcode(formula)+' | '+view+' | ['+Path(r['path']).name+' L'+str(n)+']('+src0+') |')
        for x,ln,target,who,pp,other in xs:
            out.append((x['i'],state,primary,x['repo'],x['revision'],x['path'],x['blob'],ln,target,who,formula,repr(pp),repr(other),'原行实际作为 '+cls+'；被选正/反分支的原位置与可观察源码效果分别保留，未经运行不记设备能力。'))
            if x['tab']=='r03_b_target_actions.tsv.gz':targets_to_h1[str(x['pos'])]=(state,primary)
    for pos,(st,pri) in targets_to_h1.items():
        if pos not in rs11:continue
        i,r=rs11[pos]
        if ('r11_a_targets.tsv.gz',str(i)) in wanted:
            projection.append(('r11_a_targets.tsv.gz',i,'read' if st==READ else 'catalog' if st==ROLE else 'out',pri,'R3 target 原行与 R11 R3_target_row、真实父路径/源码目标一致；该 selector 只承担其标签或门限。'))
    b=['[CUDA 目标与架构](target-selection.md) · [GPU Wiki](../../README.md#by-problem)','找到 Sm103 时先看它是预处理条件、模板 type/tag、CMake 注册项、capability 常量，还是文件名与注释。在预处理项里给出的是被包围的实际定义/操作；多个候选宏用析取连接，不可推成全部同时要求。']
    for k,vs in sorted(buckets.items()):b+=['## '+k,'<details>\n<summary>查看原目标表达式与相应作用</summary>\n','| 条件/标签 | 同一原件的效果或登记项 | 原出处 |\n|---|---|---|\n'+'\n'.join(vs),'</details>']
    outpage(pg,'一个 SM 标签怎样影响编译、模板选择或构建登记','源中的 SM 名、编译器实际启用的宏、主机的设备选择和最终 cubin 是不同证据。以下只解释固定源码中这个出现点做了什么。','\n\n'.join(b))
    patch('programming/cuda-cpp/target-selection.md',[('r16-stated-targets','### 同名 SM 在宏、schedule、构建清单中的作用怎么分\n\n先看实际定义或控制分支，再核正常 caller 是否会实例化；源文件名或 CMake test target 只登记构建输入。 [逐作用查目标合同](target-tags-and-compiled-branches.md)')])
    dump('r16_b2_target_members.tsv.gz','member status primary repo revision path blob original_line target native_scope control actual_positive_effects alternative_effects reason',out);dump('r16_b2_R11_targets.tsv.gz','table physical status primary reason',projection);print(len(out),len(grouped),'R11',len(projection),miss)
if __name__=='__main__':run()
