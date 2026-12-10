"""Decode actual compile-time prerequisites using complete expressions, enclosing specialization, active branch, and local input definitions."""
from r16_b2_collective import outpage,esc,small
from r16_b2_casegraph import *
from r16_b2_progress import settled
import html
pg0='programming/cute-cpp/'
def sflat(s):return re.sub(r'\s+','',s).replace('cute::','')
def htmlcode(s):return '<code>'+html.escape(str(s)).replace('|','&#124;')+'</code>'
def condition(s):
    m=re.search(r'\b(static_assert|CUTE_STATIC_ASSERT(?:_V)?|CUTLASS_STATIC_ASSERT)\s*\(',s)
    if not m:return None
    start=m.end();quoted=False;q='';depth=1;cut=None;end=None
    for j in range(start,len(s)):
        ch=s[j]
        if quoted:
            if ch==q and (j==0 or s[j-1]!='\\'):quoted=False
            continue
        if ch in ('"',"'"):
            if ch=='"' and depth==1:
                prev=re.search(r',\s*$',s[start:j])
                if prev and cut is None:cut=start+prev.start()
            quoted=True;q=ch
        elif ch=='(':depth+=1
        elif ch==')':
            depth-=1
            if not depth:end=j;break
    if end is None:return None
    expr=flat(s[start:cut if cut is not None else end]);diag=flat(' '.join(re.findall(r'"([^"\n]*)"',s[cut:end]))) if cut is not None else ''
    return (m[1],expr,diag)
def category(x):
    if re.search(r'(?:is_[rtgs]mem|memory_space|DescriptorIterator|CopyAtom|TmaDescriptor|SmemCopy|Tmem|TMEM|GmemTiledCopy)',x):return '存储空间与拷贝类型'
    if re.search(r'align|Alignment|sizeof|Bits|bits|ElementSize|Bytes',x,re.I):return '对齐、位宽与存储大小'
    if re.search(r'Stages?|stage|PIPE|[Bb]arrier|Fence|Pending|GroupSize|cluster|Cluster',x):return '流水资源、参与者与 cluster'
    if re.search(r'\brank\b|kRank|size<|shape|Shape|[Ss]tride|[Dd]ivide|[Cc]osize|[Ss]wizzle|Layout|Tile|kM\b|kN\b|kK\b|[MNK]\s*[%<>]',x):return '布局、分片与维度'
    if re.search(r'is_same|is_[a-z_]+|_v\b|typename|decltype|can_implement|supports|::value|check_',x):return '类型、能力与所选重载'
    if re.search(r'__CUDA_ARCH__|SM_?\d+|ArchTag|CUTE_ARCH|CUTLASS_ARCH',x):return '编译目标与工具能力'
    return '计数、枚举与数值范围'
def question(x):
    # Generate explanations from the checked native operator. Arithmetic pairs verify only the named gate.
    s=flat(x);shortx=s.replace('cute::','')
    if re.fullmatch(r'(?:cutlass::)?detail::dependent_false(?:_v)?<.*>(?:::value)?',s) or re.fullmatch(r'sizeof\([^()]+\)\s*==\s*0',s):
        return '实例化此 fallback 会拒绝这组输入，回到同文件的偏特化或前置 if constexpr 选择受支持的操作。'
    if m:=re.fullmatch(r'!?\(?\s*([\w.:<>]+)\s*%\s*(\d+)\s*\)?\s*==\s*0',s):
        k=int(m[2]);return f'{m[1]} 须是 {k} 的倍数。{k*2} 通过整除检查，{k*2+1} 会拒绝。' if k>1 else '该余数检查的除数为 1。'
    if m:=re.fullmatch(r'([A-Za-z_][:\w.]*)\s*(>=|<=|>|<|==|!=)\s*(-?\d+)',s):
        v=int(m[3]);g=m[2];text={'==':'等于','!=':'不同于','>':'大于','<':'小于','>=':'至少为','<=':'至多为'}[g];passed={'==':v,'!=':v+1,'>':v+1,'<':v-1,'>=':v,'<=':v}[g];bad={'==':v+1,'!=':v,'>':v,'<':v,'>=':v-1,'<=':v+1}[g]
        return f'{m[1]} 应{text} {v}；在这道边界取 {passed} 通过，取 {bad} 拒绝。'
    if re.search(r'\bis_tmem\b|::is_tmem\b',s):return '检查指定 fragment/engine 的 TMEM 身份。保持 shape 相同而换用 rmem 或 shared 存储时须重新选择这条重载。' if not re.search(r'\bnot\b|!is_tmem',s) else '根据实际布尔方向判定是否允许 TMEM fragment，注意否定条件。'
    if re.search(r'\bis_[rs]mem\b',s):return '在该操作入口验证实参 engine 的地址空间；同一逻辑索引形状不能代替寄存器或共享存储要求。'
    if '%' in s and re.search(r'==\s*0|!\s*\(',s):return '按列出的各轴逐一计算余数。能铺满前一轴仍可能在另一轴留尾，须以完整合取/析取决定是否拒绝。'
    if 'is_same' in s or 'is_same_v' in s:return '按具体模板类型比较。数值位宽相同或布局元素个数相同，仍可能是不同类型；保留否定和候选分支。'
    if 'is_base_of' in s:return '检查实际 fragment/操作对象的继承关系。仅提供同名方法不能满足 base-of 的类型条件。'
    if re.search(r'\brank(?:<[^>]*>)?\(|::kRank',s):return '核指定层的 rank。合并两个 mode 或改变单个嵌套轴，会让元素总数不变而 rank 检查变化。'
    if re.search(r'\bsize<',s):return '核给出的具体 mode 或嵌套轴路径。比较两个分片时必须按各自的轴取值；整张量元素总数相等不足以通过。'
    if 'sizeof' in s or 'sizeof_bits' in s:return '按字节 sizeof 或按 bit 的 sizeof_bits 分开计算，并按表达式中的乘除换算；子字节逻辑元素与其宿主存储容器须区分。'
    if 'align' in s.lower():return '在所示类型和访问粒度上核对齐。每次若按元素计，先乘元素位宽再换字节；零偏移不验证任意后续切片。'
    if 'Stages' in s or 'stage' in s.lower():return '以该实例的真实 stage 数代入边界。主循环、变换或 epilogue 的 stage 可彼此独立；缺其中一项不能由另一条流水的深度补足。'
    if 'is_static' in s:return '形状、布局或标签需满足写明的静态条件；大小相同的 runtime int 不能充当由类型携带的静态值。'
    if re.search(r'\|\||\bor\b',s):return '列举允许的替代项。至少一项为真才通过；把全部候选都排除会在此断言拒绝。'
    if re.search(r'&&|\band\b',s):return '同一实例须同时满足所列检查。只满足其中一个子条件仍未取得此处的编译准入。'
    if re.search(r'==|!=|>=|<=|<\s*\d|>\s*\d',s):return '按该类型/索引/计数之间的实际比较判断。边界的等号和原操作数次序均参与结果。'
    if re.search(r'\bis_[a-z_]+|_v<|::value|trait',s):return '这是编译时类型谓词。按当前重载要求的真假读取；同尺寸的另一种类型或另一地址空间需要独立检验。'
    return ''
def stratify(path,expr):
    if '/__ptx/' in path or path.endswith('.ptx'):return 'ptx'
    if 'epilogue' in path:return 'epilogue'
    if 'gemm/' in path or 'conv/' in path:return 'mma'
    if 'cute/' in path and ('mma' in path or 'copy' in path):return 'atom'
    if path.startswith(('libcudacxx/','cudax/','thrust/','cub/','c2h/')):return 'cccl'
    if path.startswith('examples/'):return 'examples'
    return 'layout'
pages={k:('programming/'+('cuda-cpp' if k=='cccl' else 'ptx' if k=='ptx' else 'cute-cpp')+'/'+f+'.md',name) for k,f,name in (
('ptx','typed-ptx-static-constraints','PTX wrapper 的参与范围、语义与类型条件'),
('mma','mma-collective-compile-conditions','主循环、卷积和矩阵迭代器的编译拒绝条件'),
('epilogue','epilogue-compile-conditions','epilogue 在哪一层拒绝布局、类型与存储配置'),
('atom','atom-compile-conditions','MMA 与 Copy Atom 的源操作数条件'),
('cccl','cccl-device-compile-conditions','CCCL 设备接口的编译准入与类型性质'),
('examples','example-compile-conditions','固定 CUDA 示例对迭代器、分片和流水的检查'),
('layout','layout-compile-conditions','布局、分区与变换的编译门限'))}
def simplify_owner(who):
    return ' / '.join(v.strip().split('(')[0].strip()[:125] for v in who.split(' / ') if v.strip())[-300:]
def build():
    c=sql();closed=settled();rv=roots();groups=defaultdict(list);special=Counter()
    q="select c.*,s.a,s.b,s.statement,s.before,s.control,s.lexical_guard,s.test,u.a ulo,u.b uhi from corpus c join sites s on c.i=s.i left join units u on u.uid=s.uid where c.kind='compile assertion' order by c.blob,c.lo"
    for r in c.execute(q):
        if r['i'] in closed:continue
        if r['path'].startswith(('test/','libcudacxx/test/','cub/test/','thrust/testing/','cudax/test/')):special['fixture requires specific inputs/expected values']+=1;continue
        e=condition(r['statement'])
        if not e and str(r['lo']).isdigit():
            a=int(r['lo']);b=int(r['hi'] or a);ss=lines(r['repo'],r['blob']);e=condition('\n'.join(ss[a-1:min(len(ss),max(a+12,b))]))
        if not e:special['source spelling not resolved']+=1;continue
        macro,expr,diag=e
        if not expr or len(expr)>1100:special['long predicate']+=1;continue
        if 'test()'==expr.strip() or re.fullmatch(r'(?:\w+\s*::\s*)*\w+\s*\(\s*\)',expr) or re.fullmatch(r'[\w:<> ,]+(?:<.*?>)?\(\)',expr) and 'is_' not in expr:special['requires helper body']+=1;continue
        qt=question(expr)
        if not qt:special['uninterpreted public predicate']+=1;continue
        ow=simplify_owner(r['before']) or r['scope'].split(' / ')[0] or Path(r['path']).stem;z=stratify(r['path'],expr)
        controller=flat(r['control'])
        if 'REGISTER' in controller or len(controller)>1000:special['complex-control']+=1;continue
        # The entire original file and active nested gates are retained for each member. An alias in a different local formula isn't considered identical just by filename.
        key=(z,category(expr),sflat(expr),qt,diag,ow,controller)
        groups[key].append((dict(r),expr))
    docs=defaultdict(lambda:defaultdict(list));out=[]
    for key,xs in sorted(groups.items()):
        z,cat,pr,why,diag,ow,control=key;page,title=pages[z];tag='required-'+hash_text(repr(key))[:13]
        r,ex=sorted(xs,key=lambda x:x[0]['repo']!='reference-projects/cutlass')[0];d=page+'#'+tag
        cases='；上层 '+htmlcode(control) if control else '';orig=url(r['repo'],r['revision'],r['path'],r['a'],r['b']);target=Path(r['path']).name
        docs[z][cat].append(f'| <a id="{tag}"></a>'+htmlcode(ow)+cases+' | '+htmlcode(ex)+' | '+why+(' 原诊断 '+htmlcode(diag)+'。' if diag and len(diag)<180 else '')+' | ['+target+']('+orig+') |')
        for rr,ee in xs:out.append((rr['i'],READ,d,rr['repo'],rr['revision'],rr['path'],rr['blob'],rr['a'],rr['b'],rr['before'],rr['control'],rr['lexical_guard'],ee,diag,why))
    for z,cats in docs.items():
        page,title=pages[z];b=['[编译问题入口](../cute-cpp/diagnosing-instantiation-errors.md) · [GPU Wiki](../../README.md#by-problem)']
        for cat,rs in sorted(cats.items()):b+=['## '+cat,'<details>\n<summary>按原特化与源条件查看</summary>\n','| 适用原模板/函数与分支 | 要求为真的条件 | 如何判断 | 固定出处 |\n|---|---|---|---|\n'+'\n'.join(rs),'</details>']
        outpage(page,title,'从编译器指出的第一个断言进入，匹配实际使用的模板/函数、操作数与分支。下列条件在对应代码路径被实例化时为必要条件；通过这一条后还要核同一特化的其余约束。数值例只验证写明的谓词，设备执行结果另取。','\n\n'.join(b))
    links=' · '.join('['+pages[z][1]+'](../'+pages[z][0].split('/',1)[1]+')' for z in sorted(docs));patch('programming/cute-cpp/diagnosing-instantiation-errors.md',[('r16-native-errors','### 按被拒绝的组件找具体谓词\n\n在诊断栈保留原特化和第一个失败源行。比较邻近案例时，只更换此门限的一个参数，再核其他层。 '+links)])
    dump('r16_b2_guard_members.tsv.gz','member status primary repo revision path blob first last caller branch preprocessor actual_predicate original_diagnostic reason',out);print('checks',len(out),'conditions',len(groups),'exceptions',special)
if __name__=='__main__':build()
