"""Close remaining explicit assertions/returns/aliases only when a complete original statement and branch are visible."""
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_cpp_symbols import SDB
from r16_b2_guard import condition
from r16_b2_compact_bindings import trienode
from r16_b2_sites import clean
import sqlite3,html
def cc(s):return '<code>'+html.escape(s).replace('|','&#124;')+'</code>'
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;sidx=sqlite3.connect(SDB);sidx.row_factory=sqlite3.Row;openids={int(r['member']) for r in rows('r16_a2_h1_open.tsv.gz')}
    if (D/'r16_a2_cpp_tail_members.tsv.gz').exists():openids|={int(r['member'])for r in rows('r16_a2_cpp_tail_members.tsv.gz')}
    grouped=defaultdict(list);returns=[];proof=[];snaps={}
    query="""select h.*, s.a, s.b,s.statement,s.statement_type,s.before,s.control,s.lexical_guard,u.name owner,u.a ua,u.b ub,u.bodyhash from h join sites s using(i) left join units u using(uid) where h.kind in ('compile assertion','函数返回式','具名类型关系','具名枚举的声明值','预处理分支生效的宏','配置常量','编译期类型绑定','测试/运行检验片段') order by repo,path,lo"""
    for r in c.execute(query):
        if r['i'] not in openids:continue
        key=(r['repo'],r['path'],r['blob'])
        if key not in snaps:snaps[key]=c.execute('select raw from sources where repo=? and path=? and blob=?',key).fetchone()[0].splitlines()
        l=snaps[key];n=r['lo'];raw='\n'.join(l[n-1:min(len(l),int(r['hi'] or n)+18)]);line=l[n-1];callee=''
        cond='；'.join(x for x in (r['lexical_guard'],r['control']) if x);owner=r['before'] or r['owner'] or r['scope'] or Path(r['path']).stem
        if len(cond)>1250:continue
        kind=r['kind'];stmt='';hi=n;desc='';extra=''
        if kind=='compile assertion':
            if not re.search(r'\b(static_assert|CUTE_STATIC_ASSERT(?:_V)?|CUTLASS_STATIC_ASSERT)\s*\(',line):continue
            atom=condition(raw)
            if not atom:continue
            macro,expr,message=atom;stmt=expr;signature='必要编译条件';hi=n+raw[:raw.find(';') if ';' in raw else len(line)].count('\n')
            if len(stmt)>1600:continue
            if 'dependent_false' in expr or expr.replace(' ','')in ('false','false_type::value'):
                signature='禁止实例化的后备路径';desc='选到该 fallback 时触发编译错误；前级 tag/偏特化、编译 guard 或 if constexpr 能否选到受支持实现，必须由同一版本真正的候选集决定。'
            elif 'offsetof' in expr:signature='ABI 字段偏移';desc='保持原结构体和字段的 byte offset；总类型大小一致仍可能因字段重排或 packing 不同而失败。'
            elif 'sizeof' in expr:signature='类型大小/存储布局';desc='sizeof 计对象表示的字节数，不能只比较元素个数或 C++ 类型名字；按原等号和对齐条件判断。'
            elif any(s in expr for s in ('is_same','is_base_of','is_void','is_gmem','is_rmem','is_smem','is_tmem')):signature='类型与空间';desc='逐个判断指定类型/继承、空类型或存储空间；逻辑与、或、否定的次序和实际模板绑定均保留。'
            elif re.search(r'size\s*<|rank\s*\(|shape\s*\(|%|[<>]=|==',expr):signature='维度、层级及整除';desc='代入真实模板和形状，按轴、整数余数与原比较符读取。另一维恰好相同不能替代这一维。'
            else:signature='编译谓词';desc='该特化的显式断言要求所列谓词为真；原名字、guard 及调用层限制其适用性。'
            # Show the definition of a nonstandard pure helper when it can be resolved uniquely in this exact parent.
            helper=re.search(r'(?:^|[!\s(])(?:\w+::)*([A-Za-z_]\w+)\s*(?:<[^;]*>)?\s*\(\s*\)\s*$',expr)
            if helper and not any(v in expr for v in ('is_same','is_base_of','is_void','dependent_false','size','rank')):
                ds=sidx.execute('select * from symbols where repo=? and symbol=?',(r['repo'],helper[1])).fetchall();vs={s['digest']:s for s in ds}
                if len(vs)==1:
                    d=next(iter(vs.values()));extra=' ['+helper[1]+' 定义]('+ref(r['repo'],r['revision'],d['path'],d['a'],d['b'])+')'
                else:continue
            if message and len(message)<180:extra+='；原诊断 '+cc(message)
        elif kind=='函数返回式':
            if not re.search(r'\breturn\b',line):continue
            mm=re.search(r'\breturn\s+([^;]{1,550});',raw,re.S)
            if not mm:continue
            stmt=' '.join(mm[1].split());hi=n+raw[:mm.end()].count('\n');signature='返回表达式';desc='按当前函数和控制条件返回精确表达式；引用、可选无值、状态码和输出 tensor 具有不同调用合同。'
            if 'reinterpret_cast' in stmt:desc='这里重新解释相同位模式或指针，和数值精度转换不同；源对象大小、可访问空间、别名及对齐条件由调用上下文决定。'
        elif kind in ('具名类型关系','编译期类型绑定','配置常量'):
            if not re.search(r'\busing\b|\btypedef\b|\benum\b|\bconstexpr\b|^\s*#\s*define',line):continue
            mm=re.search(r'(?:\busing\s+[\w:]+\s*=|\btypedef\b|\b(?:enum|constexpr)\b)([^;]{1,1050});',raw,re.S)
            if not mm:continue
            stmt=' '.join(mm[0].split());hi=n+raw[:mm.end()].count('\n');signature='具名类型或枚举';desc='原声明固定关联类型、枚举身份或常量。类型名的转发不能证明期望的 epilogue/launch 已消费它；实际控制分支与调用位置另列。'
        elif kind=='具名枚举的声明值':
            mt=re.match(r'\s*([A-Za-z_]\w*)\s*(?:=\s*([^,}\n]+))?[,}]',line)
            if not mt:continue
            stmt=mt[1]+(' = '+mt[2] if mt[2] else '（原声明未给显式数值）');signature='枚举成员';desc='保留原枚举、显式整数/位掩码或隐式顺序。未给数值的成员不能按另一版本的 ordinal 做 ABI 交换。'
        elif kind=='预处理分支生效的宏':
            first=re.match(r'\s*#\s*define\s+([A-Za-z_]\w*(?:\([^)]*\))?)\s*(.*)',line)
            if not first:continue
            while hi<len(l) and l[hi-1].rstrip().endswith('\\') and hi-n<22:hi+=1
            stmt=' '.join(' '.join(l[n-1:hi]).split()).replace('\\ ','');signature='预处理宏';desc='宏在所列守卫为真时建立这个替换；它是编译期条件。没有从预处理 token 暗推实际装载的 GPU 版本。'
        elif kind=='测试/运行检验片段':
            mm=re.search(r'\b(?:TORCH_CHECK|ASSERT_\w+|EXPECT_\w+|TEST_[FP]|CUTE_STATIC_ASSERT)\s*\(',line)
            if not mm:continue
            stmt=r['statement']
            if len(stmt)>550 or '...' in stmt:continue
            hi=r['b'];signature='实际检验或用例注册';desc='检查与测试体的注册是两步。只有给出实际断言/保护谓词时才可据其判断源级验收条件。'
        if not stmt:continue
        pg='programming/cute-cpp/diagnosing-instantiation-errors.md' if 'cutlass/' in r['path'] or 'cute::' in stmt else 'programming/cuda-cpp/sm-specific-library-preconditions.md';sig=(pg,signature,stmt,cond,desc,extra);grouped[sig].append((dict(r),n,hi,owner))
    docs=defaultdict(lambda:defaultdict(list))
    for (pg,sig,stmt,guard,why,extra),hits in sorted(grouped.items(),key=lambda a:repr(a[0])):
        tag='reviewed-native-'+digest(repr((pg,sig,stmt,guard,why,extra)))[:14];ad=pg+'#'+tag
        dom=defaultdict(set)
        for r,n,h,o in hits:dom[r['repo'].split('/')[-1]+'@'+r['revision'][:8]].add(Path(r['path']).name+':'+str(n)+' '+o.rsplit(' / ',1)[-1][:105])
        r,n,h,_=hits[0];scope='；'.join(html.escape(k)+' '+html.escape(trienode(v)) for k,v in sorted(dom.items()))
        docs[pg][sig].append('| <a id="'+tag+'"></a>'+cc(stmt)+' | '+cc(guard or '原作用域')+' | '+why+extra+' | '+scope+' [原段]('+ref(r['repo'],r['revision'],r['path'],n,h)+') |')
        for r,n,h,o in hits:
            actual='\n'.join(snaps[r['repo'],r['path'],r['blob']][n-1:h]);returns.append((r['i'],READ,ad,why,r['repo'],r['revision'],r['path'],r['blob'],n,h,digest(actual)));proof.append((r['i'],ad,o,r['ua'],r['ub'],r['bodyhash'],stmt,guard,extra))
    for pg,bins in docs.items():
        body='先查看实际是声明、编译拒绝、运行时检验还是返回对象。对比两个配置时改变一个明确的输入，核原类型/模板、preprocessor guard 和上层控制。文件/代码证据能够证明该静态关系，不能代替设备运行。'
        for k,items in bins.items():body+='\n\n<details>\n<summary>'+k+'</summary>\n\n| 精确条件或返回值 | 守卫 | 解释 | 原范围和出处 |\n|---|---|---|---|\n'+'\n'.join(items)+'\n\n</details>'
        wiki_section(pg,'client-abi-fallback-and-return','当源断言拒绝、ABI 不符或函数提前返回时怎样定位？',body)
    save('r16_a2_cpp_tail_members.tsv.gz','member status primary reason repo revision path blob lo hi source_sha256',returns);save('r16_a2_cpp_tail_witness.tsv.gz','member primary owner scope_first scope_last scope_sha256 condition_or_value guard supporting_definition',proof);print('resolved',len(returns))
if __name__=='__main__':run()
