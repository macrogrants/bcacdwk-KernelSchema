from r16_b2_casegraph import *
from r16_b2_collective import outpage,esc
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
from functools import lru_cache
pg='programming/ptx/representation-and-memory-operands.md'
meanings={
'prmt':'按 selector 取/重排两个 32-bit 源中的字节；无专用模式时每个目的字节取一个 4-bit 选择字段。',
'lop3':'对三个 32-bit 源的对应位查 8-bit 布尔真值表；同样的三源操作数可因 LUT 不同而得到相反结果。',
'cvt':'按列出的源与目的格式转换，保留舍入、饱和或打包修饰。目的类型在源类型之前。',
'shfl':'在显式参与掩码内按指定 up/down/bfly/idx 方式取另一 lane 的值；参与者与可取的源 lane 要另核。',
'elect':'在参与集合中选出一名 lane；只有对应谓词为真者执行其后的单发起者操作。',
'redux':'在参与的 warp lanes 上执行指定 min/max/add 等规约，按完整数据类型与 NaN 修饰解释。',
'vote':'收集参与 lane 的谓词；ballot 结果每一位对应一个 lane。','bfe':'按起始 bit 与长度提取位域；有符号和无符号扩展依末尾类型。',
'isspacep':'查询地址是否属于所列 PTX 空间，得到谓词，未搬运该地址的数据。','mapa':'将共享地址映射到 cluster 中指定 CTA；仍需由实际 load/store 和完成协议移送或消费数据。',
'prefetch':'提示相应地址和缓存层级；指令本身不向调用者返回被读数据。','setmaxnreg':'按 inc 或 dec 调整协作参与者的寄存器预算；升额可能等待其他组释放资源。',
'bar':'按完整 sync/arrive/red 模式操作指定 barrier；单次 arrive 不能替代参与者等待。',
'movmatrix':'在 warp 的寄存器分片间按指定矩阵操作重排；输入输出布局取此完整变体。',
'clusterlaunchcontrol':'操作 cluster launch control 的取消请求或已取得的结果；发起请求与从结果提取 CTA 标识是不同步骤。'}
def decode(sp,assembly):
    fam=sp.split('.')[0];fields=sp.split('.');shape=re.search(r'(?:^|\.)m(\d+)n(\d+)k(\d+)(?:\.|$)',sp)
    def note(xs):return '，'.join(xs)
    parts=[]
    if fam in ('mma','wgmma','tcgen05') and (fam in ('mma','wgmma') or '.mma' in sp):
        group=re.search(r'cta_group::([12])',sp);knd=re.search(r'kind::([a-z0-9_]+)',sp)
        if shape:parts.append('指令逻辑 M×N×K 为 '+'×'.join(shape.groups()))
        if group:parts.append('CTA group='+group[1])
        if knd:parts.append('MMA kind='+knd[1])
        layouts=[f for f in fields if f in ('row','col')];dtype=[f for f in fields if re.fullmatch(r'(?:[sufb]\d+|bf16|tf32|e[2345]m[123]|ue8m0|b1)',f)]
        if layouts:parts.append('A/B 布局 '+ '/'.join(layouts))
        if dtype:parts.append('依源形式列出的类型序列 '+ '/'.join(dtype))
        if '.sp' in sp:parts.append('稀疏形式另需对应 metadata')
        if 'block_scale' in sp:parts.append('block scale 是额外的操作数协议')
        if 'satfinite' in sp:parts.append('含 satfinite 模式')
        return '矩阵与精度',('warp 级同步 MMA' if fam=='mma' else 'warpgroup 异步 MMA' if fam=='wgmma' else '第五代 tensor-core 异步矩阵操作')+'。'+note(parts)+'。'
    if fam=='tcgen05':
        mode=fields[1] if len(fields)>1 else ''
        if mode in ('ld','st'):action='TMEM → 寄存器' if mode=='ld' else '寄存器 → TMEM'
        elif mode in ('alloc','dealloc','relinquish_alloc_permit'):action='TMEM 分配、释放或交还分配权中的 '+mode
        elif mode in ('wait','fence','commit'):action='在第五代 tensor-memory/MMA 协议中处理 '+mode+'；按完整后缀选择正确方向和作用域'
        else:action='第五代 tensor-memory/MMA 的 '+mode+' 操作'
        return 'TMEM 生命周期与搬运',action+'。变体的 tile/宽度、CTA group 和同步限定取本行的完整拼写。'
    if fam=='cp':
        group='bulk group' if 'bulk_group' in sp else 'mbarrier 完成的事务字节' if 'mbarrier' in sp else 'cp.async 的组提交或等待' if any(v in sp for v in ('wait','commit')) else '该异步拷贝对应的完成事件'
        direction='global → shared' if re.search(r'shared(?:::cta|::cluster)?\.global',sp) else 'shared → global' if re.search(r'global\.shared',sp) else '按实际源和目的空间'
        return '异步拷贝与屏障',direction+'；'+group+'。有 .tensor 的形式还须给匹配的 tensor-map 和坐标；multi-CTA 分发需遵守相应目标限定。'
    if fam=='mbarrier':
        op='.'.join(fields[1:]);return '异步拷贝与屏障','针对 mbarrier 的 '+op+'。以实际 barrier 地址和 phase/token 配对到达、事务字节或完成检查；一次 try_wait 还需检查返回谓词。'
    if fam=='fence':return '内存顺序与地址','按所列代理/作用域建立顺序。fence 不提供某次异步复制已经写完的独立证明。'
    if fam=='multimem':
        op=fields[1] if len(fields)>1 else ''
        return '多端点与普通访存',{'ld_reduce':'从 multimem 地址对应的多个位置读取，并按指定算子规约为结果。','red':'对 multimem 地址对应的位置执行指定规约写入。','st':'向 multimem 地址对应的位置写入。'}.get(op,'核多端点操作 '+op+' 的源目的和作用域。')+'内存序、scope、标量或向量类型保留在完整拼写。'
    if fam in ('ld','st','ldmatrix','red'):
        v=next((x for x in fields if re.fullmatch(r'v\d+',x)),None);d=next((x for x in reversed(fields) if re.fullmatch(r'(?:[subf]\d+|bf16|e\dm\d)',x)),None);space=next((x for x in fields if x in ('global','local','shared','shared::cta','shared::cluster','const','param')),'按接口给定的地址空间')
        desc={'ld':'从','st':'写入','ldmatrix':'warp 协作从','red':'向'}[fam]+space+{'ld':'读入结果','st':'存储','ldmatrix':'读入矩阵寄存器片段','red':'执行归约写入'}[fam]
        return '多端点与普通访存',desc+'。'+(('向量 '+v+'，') if v else '')+('类型 '+d+'。' if d else '保留该形式的打包类型。')+'修饰符影响可见性、完成/缓存或空间范围，不能仅用相同字节数互换。'
    if fam=='tensormap':return '内存顺序与地址','更新或访问 tensor-map 的指定字段/代理。更换维度、stride、元素步长或地址后，独立核调用中的 descriptor 发布与可见性。'
    if fam in meanings:
        msg=meanings[fam]
        if fam=='prmt':
            imm=re.search(r'\bprmt\.b32\s+[^;]+,\s*(0x[0-9a-fA-F]{1,8})\s*;',assembly)
            if imm:msg+=' 本模板的 selector='+imm[1]+'。'
        if fam=='lop3':
            imm=re.search(r'\blop3\.b32\s+[^;]+,\s*(0x[0-9a-fA-F]{1,2})\s*;',assembly)
            if imm:msg+=' 此处 LUT='+imm[1]+'。'
        return '字节、位与 warp 运算' if fam in ('prmt','lop3','cvt','vote','redux','shfl','elect','bfe','movmatrix') else '内存顺序与地址',msg
    return '', ''
@lru_cache(256)
def ranges(repo,bl):
    ss=lines(repo,bl);raw='\n'.join(ss).encode();mask=clean(raw,True);cl=clean(raw);br=pair(mask);breaks=[0,*[m.end() for m in re.finditer(b'\n',raw)]];span=[];starts=[]
    for m in re.finditer(rb'\b(?:asm|__asm__)\s*(?:(?:__)?volatile(?:__)?\s*)?\(',mask):
        end=br.get(m.end()-1)
        if end is None:continue
        a=bisect.bisect_right(breaks,m.start());b=bisect.bisect_right(breaks,end)
        asm=data(cl[m.end():end]);frags=list(re.finditer(r'"((?:\\.|[^"\\])*)"',asm,re.S));text=''.join(f[1] for f in frags);starts.append(a);span.append((a,b,asm,text))
    return ss,starts,span
def run():
    c=sql();done=settled();groups=defaultdict(list);out=[];sk=Counter()
    for r in c.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard from corpus c join sites s on c.i=s.i where c.kind='PTX spelling' order by c.blob,c.lo"):
        if r['i'] in done:continue
        sp=r['phrase'].split('；')[0].strip();repo=r['repo'];p=r['path'];bl=r['blob']
        try:n=int(r['lo'])
        except(ValueError,TypeError):sk['特殊原件']+=1;continue
        ss,ss0,ar=ranges(repo,bl);j=bisect.bisect_right(ss0,n)-1;item=ar[j] if j>=0 and n<=ar[j][1] else None;raw=ss[n-1].strip();stmt=r['statement'];w=r['before'] or r['scope'];dest=''
        if not item:
            if re.search(r'\b(?:static_assert|CUTE_STATIC_ASSERT(?:_V)?|assert|CUTE_INVALID_CONTROL_PATH|printf|fprintf|throw)\b',stmt) and sp in stmt and re.search(r'"[^"]*'+re.escape(sp),stmt):
                out.append((r['i'],ROLE,'',repo,r['revision'],p,bl,n,n,w,r['lexical_guard'],sp,'诊断/错误信息的字面内容','该位置的指令拼写只在诊断字符串出现；原断言或 fallback 的触发条件独立在其源范围。'));continue
            if raw.startswith(('//','*','/*')) and sp in raw:
                out.append((r['i'],ROLE,'',repo,r['revision'],p,bl,n,n,w,r['lexical_guard'],sp,'原注释记录拼法','该提取项是注释中的拼写；实际 asm、使用方门禁或测量须由对应原件承担。'));continue
            sk['非确定内联 / 单独复核']+=1;continue
        a,b,asm,text=item
        if sp not in text:sk['not in this literal']+=1;continue
        # May be a prefix, as when a suffix is composed from another C++ token. Only claim the explicit fixed literal here.
        modes=set(re.findall(r'(?<![\w.])'+re.escape(sp)+r'[\w.:]*',text));full=next(iter(modes)) if len(modes)==1 else sp
        fam,ex=decode(full,text)
        if not fam:sk['undecoded']+=1;continue
        key=fam,full,ex;groups[key].append((r['i'],repo,r['revision'],p,bl,n,a,b,w,r['lexical_guard'],hash_text(asm),text))
    docs=defaultdict(list)
    for (fam,sp,ex),xs in sorted(groups.items()):
        tag='form-'+hash_text(repr((sp,ex)))[:12];r=sorted(xs,key=lambda z:z[1] not in ('reference-projects/cutlass','reference-projects/flashinfer/3rdparty/cccl'))[0];link=url(r[1],r[2],r[3],r[6],r[7])
        docs[fam].append('| <a id="'+tag+'"></a>'+htmlcode(sp)+' | '+ex+' | ['+Path(r[3]).name+' L'+str(r[6])+']('+link+') |')
        out.extend((i,READ,pg+'#'+tag,repo,rv,p,bl,a,b,w,g,sp,fh,ex) for i,repo,rv,p,bl,n,a,b,w,g,fh,text in xs)
    body=['[操作数和编译目标](decoding-memory-and-matrix-forms.md) · [GPU Wiki](../../README.md#by-problem)']
    for group,rs in sorted(docs.items()):
        body+=['## '+group,'<details>\n<summary>查看固定内联汇编中实际出现的形式</summary>\n','| 固定字符串的指令形式 | 输入、方向与要核的边界 | 原实现 |\n|---|---|---|\n'+'\n'.join(rs),'</details>']
    outpage(pg,'从实际 PTX 形式判断操作数、完成协议和地址范围','先看操作类，再读形状、元素类型、地址空间、内存序和 CTA group。只登记真实内联汇编中的形式；每条原实现有自己的编译 guard。本表回答写明形式的接口语义。要证明目标卡发射，还要取同一函数的实际 cubin 和同次采集。','\n\n'.join(body))
    patch('programming/ptx/decoding-memory-and-matrix-forms.md',[('r16-inline-variants','### 从原内联字符串区分同名前缀的操作\n\n同为 load，TMEM→寄存器、共享矩阵 fragment 和 multimem 多端点规约所需操作数与完成事件各异。将实际 spelling 和 wrapper 调用位置配对。[查编译源中的确切形式](representation-and-memory-operands.md)')])
    dump('r16_b2_ptx_members.tsv.gz','member status primary repo revision path blob first last caller guard actual_form assembly_fingerprint_or_source_role reason',out);print(len(out),len(groups),sk)
if __name__=='__main__':run()
