"""Read the selected question in the original defining syntax, retaining all locations and decisions."""
import ast,html,sqlite3
from r16_a2_core import *
from r16_a2_r11_match import numbers
from r16_a2_footprints import Visitor
from r16_a2_python_guards import gate_context,code,flat
from r16_a2_r11_cells import classify,relation_purpose,is_admin
from r16_b2_sites import cpp,perline_guard
from r16_a2_db import DB
from r03_b_source import shortexpr
from r16_a2_dynamic_calls import extra
PG='programming/cuda-cpp/sm-specific-library-preconditions.md'
CP='programming/cute-cpp/diagnosing-instantiation-errors.md'
PROF='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-capture-and-replay.md'
def norms(s):return re.sub(r'\s+','',s).replace('::','.').replace('&&','and').replace('||','or').replace('!','not').replace(';','').lower()
def ctext(n):return ' '.join(n.text.decode(errors='replace').split()) if n else ''
def scoped(n,vi):
    fs=vi.scopes.get(n,());return '.'.join(q.name for q in fs) or '模块'
def body_ast(n,vi):
    if isinstance(n,(ast.If,ast.While)):return flat(n.test)
    if isinstance(n,ast.For):return flat(n.target)+' in '+flat(n.iter)
    if isinstance(n,ast.FunctionDef):return n.name+'('+flat(n.args)+')'
    return flat(n)
def ownchildren(f,vi):
    return [z for z in ast.walk(f) if z is not f and vi.scopes.get(z,())==vi.scopes[f]]
def api_class(p,k,sub):
    if k in ('工具选项','目标/选项') and any(t in (sub+' '+p) for t in ('ncu','profile','nsys')):return PROF
    if k in ('编译门禁','绑定','枚举接口','类型声明','条件编译','常数声明'):return CP if ('cutlass' in p or 'cute' in p or 'gemm' in p) else PG
    return classify(sub,p)[1]
def project():
    name='r16_a2_R11_project_tail.tsv.gz';origbf='r16_a2_projection_targets_members.tsv.gz';skip={(r['table'],r['physical']) for f in ('r16_a2_R11_B_help.tsv.gz','r16_b2_R11_client_interfaces.tsv.gz') for r in rows(f)}
    items=defaultdict(list);expected={}
    for r in rows('r16_b2_a_R11_residual_keys.tsv.gz'):
        if (r['table'],r['physical']) in skip:continue
        items[r['repo'],r['revision'],r['path'],r['blob']].append(('R11',(r['table'],r['physical']),r['kind'],r['subject'],numbers(r['original_locations'])))
    hids={r['member'] for f in ('r16_a2_h1_open.tsv.gz',origbf) if (D/f).exists() for r in rows(f)}-{r['member'] for r in rows('r16_a2_native_B_help.tsv.gz')}
    actions=defaultdict(list)
    for r in rows('r03_b_target_actions.tsv.gz'):actions[r['repo'],r['path'],r['blob'],r['hit_line']].append(r)
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row
    for r in db.execute("select * from h where tab='r03_b_target_actions.tsv.gz'"):
        if str(r['i']) not in hids:continue
        keys=actions[r['repo'],r['path'],r['blob'],str(r['lo'])]
        assert keys
        items[r['repo'],r['revision'],r['path'],r['blob']].append(('H1',r['i'],'原 R3 目标标识',','.join(dict.fromkeys(k['target'] for k in keys)),[r['lo']]))
    native=[];r11=[];proof=[];docs=defaultdict(lambda:defaultdict(dict));unmatched=[]
    for (rp,rev,p,bl),rr in items.items():
        sb,ls=original(rp,rev,p);assert sb==bl;raw='\n'.join(ls);py=p.endswith('.py');cc=Path(p).suffix.lower() in ('.cu','.cuh','.cc','.cpp','.c','.cxx','.inl','.hpp','.h','.inc','.hh')
        pi=defaultdict(list);ci=defaultdict(list);cs=perline_guard(ls);vi=None
        if py:
            try:
                tr=ast.parse(raw);vi=Visitor();vi.visit(tr)
                for n in ast.walk(tr):
                    if isinstance(n,(ast.stmt,ast.Call,ast.Compare,ast.Constant,ast.comprehension)) and hasattr(n,'lineno'):
                        pi[n.lineno].append(n)
            except SyntaxError:pass
        if cc:
            tr=cpp.parse(raw.encode());stack=[tr.root_node]
            while stack:
                n=stack.pop();ci[n.start_point.row+1].append(n)
                stack.extend(reversed(n.named_children))
        for axis,kid,k,sub,ns in rr:
            if k=='r11_a_project_docs.tsv' or k=='原章局部阈值':continue
            is_target=axis=='H1' or (isinstance(kid,tuple) and kid[0]=='r11_a_targets.tsv.gz')
            todo=[];ad='';status='read';pg=api_class(p,k,sub);descr='';category=''
            for a in ns:
                line=ls[a-1].strip();f=norms(sub);src='';result='';scope='';guard='';hi=a;markers=[];ev=[]
                if is_target:
                    # Literal aliases can be documentation labels, enum/initializer data, build inputs, actual return/error or runtime conditions.
                    has=re.search(r'sm[_ -]?(?:90|100|103|110|120|121)|compute[_-]?(?:9|10|12)|b[23]00|gb[123]00|h[12]00|a100|blackwell|hopper|tma|fp4',line,re.I)
                    if not has and sub and not any(norms(x) in norms(line) for x in sub.split(',')):break
                    category='目标选择、编译或名称登记';src=line;pg=PG
                    if vi:
                        opt=[n for n in pi[a] if isinstance(n,ast.stmt) and not isinstance(n,(ast.FunctionDef,ast.ClassDef))]
                        if not opt:
                            nodes=[n for n in pi[a] if isinstance(n,ast.Constant)];v0=nodes[0] if nodes else None
                            st=vi.until(v0,lambda n:isinstance(n,ast.stmt)) if v0 else None
                        else:st=opt[0]
                        if st:
                            scope=scoped(st,vi);guard=' ∧ '.join(gate_context(st,vi))
                            if isinstance(st,ast.If):src='if '+flat(st.test);result='；'.join(body_ast(z,vi) for z in st.body[:1]); descr='在此固定软件分支以原操作数选择动作。'
                            elif isinstance(st,(ast.Raise,ast.Return)):src=flat(st);result='异常退出' if isinstance(st,ast.Raise) else '返回给 '+scope;descr='该路径按先前条件触发或返回；错误信息的支持清单不替代实际 dispatch。'
                            elif isinstance(st,(ast.Assign,ast.AnnAssign)):result='赋给 '+(', '.join(flat(z) for z in st.targets) if isinstance(st,ast.Assign) else flat(st.target));descr='这一行在宿主代码中配置、选择或命名目标。只解释此映射的实际持有者。'
                            else:result=type(st).__name__+' @ '+scope
                    elif cc:
                        guard=' ∧ '.join(cs[a-1]);result='编译分支/入口' if line.startswith('#') else '模板实参或程序内命名'
                    if not result:result='构建编译参数' if re.search('gencode|CMAKE|CUDA_ARCHITECTURES|nvcc|compute_',line,re.I) else '手册、列表或目标标签'
                    if 'gencode' in line:descr='构建列中的 arch=compute_* 与 code=sm_* 分别指定虚拟架构和实际机器目标，未证明链接、装载与设备执行。'
                    admin=is_admin(p) or re.search(r'(^gpu-wiki/|/anonymiz|/README|\.md$|\.rst$|index\.json$|/prompts/|/assets/schema/)',p,re.I)
                    if (admin or k.startswith(('字典标签','目标字样','注释或文档','作者文档'))) and not (('gencode' in line or 'if ' in src or 'return ' in src or 'raise ' in src) and not admin):status='catalog'
                    descr=descr or '只认固定源码中该标识所参与的成员、表达式或编译动作，实际 GPU 支持需要可用实例、目标及运行证据。'
                elif k in ('工具选项','目标/选项'):
                    if not(sub and (sub.lower() in line.lower() or any(t and t in line for t in re.split(r'\s*\|\s*|\s+',sub)))):break
                    category='工具参数及其作用位置';b=a
                    while b<len(ls) and ls[b-1].rstrip().endswith(chr(92)) and b-a<25:b+=1
                    src=' '.join(x.strip().rstrip(chr(92)) for x in ls[a-1:b]);hi=b;result='作者调用/选项范例'
                    if vi and vi.calls[a]:
                        call=vi.calls[a][0];src=flat(call);hi=call.end_lineno;scope=scoped(call,vi);result=flat(call.func)
                    descr='打印摘要、过滤 launch、收集指标、报告导出等分别按原参数与消费者。脚本自身参数只在转交实际工具时才成为采集器参数。'
                elif vi:
                    cand=[n for n in pi[a] if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and (norms(n.name)==f.split('(')[0] or f.endswith(norms(n.name)))]
                    if k in ('实际调用的入口','返回对象合同') and cand:
                        n=cand[0];nodes=ownchildren(n,vi);rets=[z for z in nodes if isinstance(z,ast.Return)]
                        calls=[z for z in nodes if isinstance(z,ast.Call) and not flat(z.func).startswith(('print','len','int','tuple','isinstance','str'))]
                        category='函数的返回、验证或下游调用';src=n.name+'('+flat(n.args)+')';scope=scoped(n,vi);hi=n.end_lineno
                        if k=='返回对象合同' and not rets:result='函数没有显式 return，正常落尾返回 None'
                        else:
                            outputs=[('若 '+(' ∧ '.join(gate_context(z,vi)))+' 则 ' if gate_context(z,vi) else '')+(flat(z.value) if z.value else 'None') for z in rets]
                            result='；'.join(dict.fromkeys(outputs)) or '正常落尾返回 None'
                        ev=[(z.lineno,flat(z.func)) for z in calls];markers=[(z.lineno,flat(z.test)) for z in nodes if isinstance(z,ast.Assert)]
                        descr='沿函数的精确形参与全部显式 return 读取返回物；同一作用域的条件与实际下游调用另存于原函数。'
                    else:
                        check=[z for z in pi[a] if isinstance(z,(ast.Assert,ast.If)) and (norms(shortexpr(ast.unparse(z.test))) in (f,f.strip('()')) or f in norms(flat(z.test)) or f==norms(shortexpr(ast.unparse(z.test))).strip('()'))]
                        calls=[z for z in pi[a] if isinstance(z,ast.Call) and (norms(flat(z.func))==f or norms(flat(z.func)).endswith('.'+f) or norms(flat(z))==f)]
                        if k in ('运行前提','编译门禁','条件编译') and check:
                            n=check[0];src=flat(n.test);scope=scoped(n,vi);guard=' ∧ '.join(gate_context(n,vi));category='运行前提与拒绝';result=('断言失败抛出 AssertionError' if isinstance(n,ast.Assert) else '；'.join(body_ast(z,vi) for z in n.body[:1]));hi=n.test.end_lineno;descr='原谓词的方向、字面值和命中时的实际动作一起判断。元数据筛选、测试和 kernel 输入拒绝分别限于原入口。'
                        elif calls:
                            n=calls[0];src=flat(n);scope=scoped(n,vi);guard=' ∧ '.join(gate_context(n,vi));hi=n.end_lineno;category='API 调用与实参';par=vi.until(n,lambda z:isinstance(z,ast.stmt));result='修饰 '+par.name+'('+flat(par.args)+')' if isinstance(par,ast.FunctionDef) else body_ast(par,vi) if par else '';descr=relation_purpose(sub,'call')
                        else:break
                elif cc:
                    ns0=ci[a];group=[]
                    if k in ('编译门禁','运行前提'):
                        group=[n for n in ns0 if n.type in ('static_assert_declaration','call_expression','if_statement') and (f in norms(ctext(n)) or norms(sub.replace('<literal>','')) in norms(ctext(n)))]
                        if group:
                            n=min(group,key=lambda x:len(x.text));cn=n.child_by_field_name('condition');src=ctext(cn) if cn else ctext(n);hi=n.end_point.row+1 if n.type!='if_statement' else (cn.end_point.row+1 if cn else a);res=n.child_by_field_name('consequence');result='编译断言须为真' if 'static_assert' in ctext(n) else (ctext(res)[:390] if res else '按该检查宏判断');category='编译或运行时谓词'
                    elif k=='条件编译':
                        if line.startswith('#') and ('if' in line or 'ifdef' in line):
                            src=line;result=next((x.strip() for x in ls[a:a+7] if x.strip() and not x.lstrip().startswith(('//','/*','*'))),'');category='条件编译'
                    elif k in ('绑定','类型声明','枚举接口','常数声明'):
                        group=[n for n in ns0 if n.type in ('alias_declaration','type_definition','declaration','enumerator','enum_specifier','init_declarator') and (f in norms(ctext(n)) or f.split('=')[0] in norms(ctext(n)))]
                        if group:
                            n=max(group,key=lambda x:(x.type=='enum_specifier' if k=='枚举接口' else x.type in ('alias_declaration','type_definition','declaration'),-len(x.text)));src=ctext(n);hi=n.end_point.row+1;result='显式类型/枚举或初值';category='类型绑定、值与枚举'
                    elif k in ('API','具名 API','实参合同','实际调用的入口','返回对象合同'):
                        group=[n for n in ns0 if n.type in ('call_expression','function_declarator','field_expression','qualified_identifier','function_definition') and (f in norms(ctext(n)) or f.split('(')[0] in norms(ctext(n)))]
                        if group:
                            n=min(group,key=lambda x:(x.type not in ('call_expression','function_declarator'),len(x.text)))
                            scope='';cur=n.parent
                            while cur:
                                if cur.type=='function_definition':scope=ctext(cur.child_by_field_name('declarator'));break
                                cur=cur.parent
                            src=ctext(n);hi=n.end_point.row+1;category='原生参数与实体'
                            if n.type=='function_declarator' and cur:
                                cs0=[cur];returns=[];issued=[]
                                while cs0:
                                    xx=cs0.pop()
                                    if xx.type=='return_statement':returns.append(ctext(xx))
                                    if xx.type=='call_expression':issued.append(ctext(xx.child_by_field_name('function')))
                                    cs0.extend(reversed(xx.named_children))
                                result='；'.join(returns) or '调用 '+', '.join(dict.fromkeys(issued));hi=cur.end_point.row+1
                            else:result='传入 '+ctext(n.parent.parent.child_by_field_name('function')) if n.parent and n.parent.type=='argument_list' and n.parent.parent and n.parent.parent.type=='call_expression' else scope or '本地声明或调用'
                    guard=' ∧ '.join(cs[a-1]);descr=relation_purpose(sub,'binding' if k=='绑定' else 'require' if k in ('条件编译','运行前提','编译门禁') else 'call')
                    if not src:break
                else:break
                if not src:break
                if is_admin(p) or p.startswith('gpu-wiki/tools/') and not 'kernel' in p.rsplit('/',1)[-1]:status='catalog'
                todo.append((a,hi,src,scope,guard,result,ev,markers,digest('\n'.join(ls[a-1:hi]))))
            if not ns or len(todo)!=len(ns):
                unmatched.append((axis,kid,k,sub,rp,rev,p,bl,ns));continue
            sg=(pg,category,sub,tuple((x[2],x[3],x[4],x[5]) for x in todo));t='scoped-source-'+digest(repr(sg))[:15];ad=pg+'#'+t
            if status=='catalog' and (not is_target or is_admin(p) or rp=='.' and 'gpu-wiki' in p):ad=''
            if ad and t not in docs[pg][category]:
                specific='<br>'.join(code(x[2]) for x in todo);effects='<br>'.join(code('；'.join(i for i in (x[4],x[5]) if i) or '此处只作标签') for x in todo)
                source=' · '.join('[L'+str(x[0])+']('+ref(rp,rev,p,x[0],x[1])+')' for x in todo);docs[pg][category][t]='| <a id="'+t+'"></a>'+code(sub or category)+' | '+specific+' | '+effects+' | '+source+' |'
            proof.append((axis,kid,rp,rev,p,bl,k,sub,json.dumps(ns),json.dumps(todo,ensure_ascii=False),status,ad))
            if axis=='H1':native.append((kid,READ if status=='read' else ROLE,ad,descr))
            else:r11.append((*kid,status,ad,descr))
    for pg,gs in docs.items():
        text='按固定位点区分目标名字、实际可执行条件、输入顺序与返回对象。一个题有多次出现时，同列给出它在所有原位点的各自语义。'
        for k,g in gs.items():text+='\n\n<details>\n<summary>'+html.escape(k)+'</summary>\n\n| 对象 | 实际参数、映射或谓词 | 分支、返回或操作 | 原件 |\n|---|---|---|---|\n'+'\n'.join(g.values())+'\n\n</details>'
        text=text.replace('/tmp/', '〈临时目录〉/')
        wiki_section(pg,'project-guards-and-return-values','原项目中的目标名、构建条件和返回值各自落在哪里？',text)
    save(name,'table physical status primary reason',r11);save(origbf,'member status primary reason',native);save('r16_a2_projection_tail_evidence.tsv.gz','axis key repo revision path blob kind subject requested_locations syntax_all status primary',proof)
    save('r16_a2_projection_unmatched.tsv.gz','axis key kind subject repo rev path blob locs',unmatched);print('R11',len(r11),'H1',len(native),'left in cases',Counter(r[0] for r in unmatched))
if __name__=='__main__':project()
